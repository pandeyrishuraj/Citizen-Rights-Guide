from rag_engine import _split_text

def test_split_text_returns_content():
    text = "This is a sentence. " * 100
    chunks = _split_text(text, chunk_size=120, overlap=20)
    assert chunks
    assert all(chunk.strip() for chunk in chunks)

def test_empty_text():
    assert _split_text("   ") == []
