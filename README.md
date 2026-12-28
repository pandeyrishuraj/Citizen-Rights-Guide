# Citizen-Rights Guide — AI-Powered RAG Chatbot

A Streamlit application that retrieves information from a small knowledge base about India's Right to Information (RTI) framework and consumer rights. It uses Sentence Transformers for embeddings and FAISS for similarity search. An optional Groq API integration can turn retrieved passages into a conversational answer; without an API key, the app displays a source-grounded extractive summary.

> **Important:** This is an educational demonstration, not legal advice. The starter knowledge base is intentionally brief. Verify current law, rules, fees, deadlines and procedures using official sources or a qualified professional.

## Features
- Ask questions about RTI and consumer rights.
- Retrieval-Augmented Generation (RAG) pipeline.
- Semantic search using `all-MiniLM-L6-v2` embeddings and FAISS.
- Displays source titles and references for retrieved content.
- Upload PDF, TXT and Markdown documents to extend the knowledge base during a session.
- Optional Groq-powered answer generation.
- Safe fallback when the knowledge base has insufficient information.

## Tech stack
Python · Streamlit · Sentence Transformers · FAISS · PyPDF · Groq API (optional)

## Run locally (Windows PowerShell)

```powershell
git clone https://github.com/YOUR_USERNAME/Citizen-Rights-Guide.git
cd Citizen-Rights-Guide
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
streamlit run app.py
```

The embedding model downloads the first time the app starts. An internet connection is required for that initial download.

## Optional LLM setup
1. Create a Groq API key from the official Groq console.
2. Put it in `.env` as `GROQ_API_KEY=your_key`.
3. Restart Streamlit.

Do not commit `.env` or expose API keys. The app works without a key, using a transparent extractive fallback.

## Add documents
Use the sidebar uploader to add PDF, TXT or Markdown files and click **Index uploaded documents**. Uploaded files are ignored by Git and are indexed in memory for the current application session. For scanned PDFs, OCR is not included; use a text-searchable PDF.

## Project structure

```text
Citizen-Rights-Guide/
├── app.py
├── rag_engine.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
├── data/
│   └── knowledge_base.md
└── tests/
    └── test_chunking.py
```

## Limitations and next improvements
- Starter knowledge base is small and must be expanded with current official documents.
- Uploaded documents are not persisted in the FAISS index between restarts.
- Scanned PDF OCR, user accounts, multilingual answers and automated legal updates are not implemented.
- Retrieval relevance depends on document quality and the embedding model.
- Do not use the output as the sole basis for legal or financial decisions.

## Official references
- RTI portal: https://rti.gov.in/
- Department of Consumer Affairs: https://consumeraffairs.nic.in/
- National Consumer Helpline: https://consumerhelpline.gov.in/
- e-Daakhil: https://e-daakhil.nic.in/
