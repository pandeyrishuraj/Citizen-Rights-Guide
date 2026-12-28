import streamlit as st
from pathlib import Path
from rag_engine import CitizenRightsRAG, load_documents, save_uploaded_files

st.set_page_config(page_title="Citizen Rights Guide", page_icon="⚖️", layout="wide")

st.markdown("""
<style>
.main {background: #f7f9fc;}
.hero {padding: 1.25rem 1.5rem; border-radius: 16px; background: linear-gradient(120deg,#14213d,#245b8f); color: white; margin-bottom: 1rem;}
.hero h1 {color:white; margin:0;}
.hero p {color:#e8f0fa; margin:.35rem 0 0 0;}
.small-note {font-size:.88rem;color:#64748b;}
.source-card {padding:.7rem 1rem;border:1px solid #dbe3ee;border-radius:10px;margin:.4rem 0;background:white;}
</style>
<div class="hero">
<h1>⚖️ Citizen-Rights Guide</h1>
<p>Ask questions about RTI and consumer rights in India. Answers are grounded in the documents shown as sources.</p>
</div>
""", unsafe_allow_html=True)

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
UPLOAD_DIR = DATA_DIR / "uploads"

@st.cache_resource(show_spinner="Loading the retrieval model…")
def get_engine():
    return CitizenRightsRAG()

try:
    engine = get_engine()
except Exception as exc:
    st.error("The retrieval model could not be initialized. Check your internet connection on the first run and install the requirements.")
    st.exception(exc)
    st.stop()

with st.sidebar:
    st.header("Knowledge base")
    st.write("The app starts with a small, curated starter knowledge base.")
    uploaded = st.file_uploader("Add PDF, TXT or Markdown files", type=["pdf", "txt", "md"], accept_multiple_files=True)
    if st.button("Index uploaded documents", use_container_width=True, disabled=not uploaded):
        paths = save_uploaded_files(uploaded, UPLOAD_DIR)
        docs = load_documents(paths)
        if docs:
            engine.add_documents(docs)
            st.success(f"Indexed {len(docs)} document section(s).")
        else:
            st.warning("No readable text was found in the uploaded files.")
    st.divider()
    st.caption("Tip: upload official Acts, rules, FAQs or government guidance to expand the knowledge base.")
    if st.button("Clear chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

st.info("This educational tool is not a lawyer and does not provide legal advice. Verify important matters with the relevant authority or a qualified professional.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("sources"):
            with st.expander("Sources used"):
                for source in msg["sources"]:
                    st.markdown(f"- **{source['title']}** — {source['reference']}")

question = st.chat_input("Example: How can I file an RTI application?")
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)
    with st.chat_message("assistant"):
        with st.spinner("Searching the knowledge base…"):
            answer, sources = engine.answer(question)
        st.markdown(answer)
        if sources:
            with st.expander("Sources used", expanded=True):
                for source in sources:
                    st.markdown(f"- **{source['title']}** — {source['reference']}")
        st.session_state.messages.append({"role": "assistant", "content": answer, "sources": sources})
