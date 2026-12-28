from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable
import re
import hashlib

import faiss
import numpy as np
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer

DATA_DIR = Path(__file__).parent / "data"
KNOWLEDGE_FILE = DATA_DIR / "knowledge_base.md"
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

@dataclass
class Document:
    text: str
    title: str
    reference: str

def _split_text(text: str, chunk_size: int = 850, overlap: int = 120) -> list[str]:
    text = re.sub(r"\s+", " ", text).strip()
    if not text:
        return []
    chunks = []
    start = 0
    while start < len(text):
        end = min(start + chunk_size, len(text))
        if end < len(text):
            boundary = text.rfind(". ", start, end)
            if boundary > start + chunk_size // 2:
                end = boundary + 1
        chunks.append(text[start:end].strip())
        if end >= len(text):
            break
        start = max(end - overlap, start + 1)
    return chunks

def load_documents(paths: Iterable[Path]) -> list[Document]:
    docs: list[Document] = []
    for path in paths:
        try:
            if path.suffix.lower() == ".pdf":
                reader = PdfReader(str(path))
                text = "\n".join(page.extract_text() or "" for page in reader.pages)
            else:
                text = path.read_text(encoding="utf-8", errors="ignore")
            for i, chunk in enumerate(_split_text(text)):
                docs.append(Document(chunk, f"{path.stem} (part {i+1})", path.name))
        except Exception:
            continue
    return docs

def load_starter_documents() -> list[Document]:
    if not KNOWLEDGE_FILE.exists():
        return []
    raw = KNOWLEDGE_FILE.read_text(encoding="utf-8")
    sections = re.split(r"(?m)^## ", raw)
    docs = []
    for section in sections:
        section = section.strip()
        if not section:
            continue
        lines = section.splitlines()
        title = lines[0].strip("# ").strip()
        body = "\n".join(lines[1:]).strip()
        for chunk in _split_text(body):
            docs.append(Document(chunk, title, "data/knowledge_base.md"))
    return docs

def save_uploaded_files(uploaded_files, destination: Path) -> list[Path]:
    destination.mkdir(parents=True, exist_ok=True)
    paths = []
    for file in uploaded_files:
        safe_name = re.sub(r"[^A-Za-z0-9._-]", "_", file.name)
        target = destination / safe_name
        target.write_bytes(file.getbuffer())
        paths.append(target)
    return paths

class CitizenRightsRAG:
    def __init__(self):
        self.model = SentenceTransformer(MODEL_NAME)
        self.documents = load_starter_documents()
        self.index = None
        self._rebuild_index()

    def _rebuild_index(self):
        if not self.documents:
            self.index = None
            return
        vectors = self.model.encode(
            [d.text for d in self.documents],
            convert_to_numpy=True,
            normalize_embeddings=True,
            show_progress_bar=False
        ).astype("float32")
        self.index = faiss.IndexFlatIP(vectors.shape[1])
        self.index.add(vectors)

    def add_documents(self, docs: list[Document]):
        self.documents.extend(docs)
        self._rebuild_index()

    def retrieve(self, question: str, k: int = 4):
        if self.index is None:
            return []
        query_vector = self.model.encode(
            [question], convert_to_numpy=True, normalize_embeddings=True
        ).astype("float32")
        scores, indices = self.index.search(query_vector, min(k, len(self.documents)))
        results = []
        for score, idx in zip(scores[0], indices[0]):
            if idx >= 0 and float(score) >= 0.22:
                results.append((float(score), self.documents[int(idx)]))
        return results

    def answer(self, question: str):
        matches = self.retrieve(question)
        if not matches:
            return (
                "I could not find enough relevant information in the current knowledge base to answer confidently. "
                "Try rephrasing your question or upload an official government document. "
                "For case-specific guidance, contact the relevant authority or a qualified legal professional.",
                []
            )

        context = "\n\n".join(
            f"[{i+1}] {doc.title}: {doc.text}" for i, (_, doc) in enumerate(matches)
        )
        answer = self._generate_answer(question, context)
        sources = []
        seen = set()
        for _, doc in matches:
            key = (doc.title, doc.reference)
            if key not in seen:
                seen.add(key)
                sources.append({"title": doc.title, "reference": doc.reference})
        return answer, sources

    def _generate_answer(self, question: str, context: str) -> str:
        # Optional hosted generation. Without a key, use a transparent extractive fallback.
        try:
            import os
            from groq import Groq
            api_key = os.getenv("GROQ_API_KEY")
            if api_key:
                client = Groq(api_key=api_key)
                completion = client.chat.completions.create(
                    model=os.getenv("GROQ_MODEL", "llama-3.1-8b-instant"),
                    temperature=0.1,
                    messages=[
                        {"role": "system", "content":
                         "You are an educational Indian citizen-rights information assistant. "
                         "Answer only from the supplied context. If context is insufficient, say so. "
                         "Do not invent legal provisions, deadlines, fees, or procedures. "
                         "Use plain language, distinguish general information from legal advice, "
                         "and mention that rules may change."},
                        {"role": "user", "content": f"Question: {question}\n\nContext:\n{context}"}
                    ],
                )
                return completion.choices[0].message.content.strip()
        except Exception:
            pass

        # Safe fallback: present the best retrieved passages rather than inventing a response.
        passages = context.split("\n\n")
        bullets = "\n".join(f"- {p.split(': ', 1)[-1]}" for p in passages[:3])
        return (
            "I found the following relevant information in the indexed knowledge base:\n\n"
            f"{bullets}\n\n"
            "This is a source-based summary, not legal advice. Check the cited source and current official guidance "
            "before acting. For a more conversational answer, configure an optional Groq API key in `.env`."
        )
