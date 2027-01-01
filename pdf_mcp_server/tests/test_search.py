import numpy as np
import pytest

from tools import search, shared
from tools.search import chunk_text


def test_chunks_overlap():
    assert chunk_text("a b c d e f", size=4, overlap=2) == ["a b c d", "c d e f"]


def test_empty_text_returns_no_chunks():
    assert chunk_text("") == []


def test_overlap_must_be_smaller_than_size():
    with pytest.raises(ValueError):
        chunk_text("a b c", size=4, overlap=4)


class FakeModel:
    """Scores a text by how often it mentions 'salary'."""

    def embed(self, texts):
        return [np.array([t.count("salary")]) for t in texts]

    def query_embed(self, query):
        return [np.array([1])]


class FakePage:
    def __init__(self, text):
        self.text = text

    def extract_text(self):
        return self.text


class FakeReader:
    def __init__(self, path):
        self.pages = [FakePage("holidays"), FakePage("salary info")]


def test_search_returns_best_page_first(tmp_path, monkeypatch):
    (tmp_path / "a.pdf").touch()
    monkeypatch.setattr(shared, "WORKSPACE", tmp_path)
    monkeypatch.setattr(search, "PdfReader", FakeReader)
    monkeypatch.setattr(search, "_get_model", lambda: FakeModel())

    results = search.search_pdfs("pay", top_k=1)

    assert len(results) == 1
    assert results[0]["file"] == "a.pdf"
    assert results[0]["page"] == 2


def test_search_empty_workspace_returns_nothing(tmp_path, monkeypatch):
    monkeypatch.setattr(shared, "WORKSPACE", tmp_path)

    assert search.search_pdfs("pay") == []
