
from rag_pipeline import extract_text, create_chunks


def test_empty_pdf_list():
    assert extract_text([]) == ""


def test_text_chunking():
    chunks = create_chunks("Python is a programming language.")
    assert len(chunks) > 0


def test_empty_text():
    assert create_chunks("") == []


def test_chunk_size():
    text = "Automation testing using Python. " * 200
    chunks = create_chunks(text)
    assert all(len(chunk) <= 1000 for chunk in chunks)


def test_content_preservation():
    text = "Cloud computing and automation testing."
    chunks = create_chunks(text)
    assert text in chunks
