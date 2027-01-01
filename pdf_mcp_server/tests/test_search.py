import pytest

from tools.search import chunk_text


def test_chunks_overlap():
    assert chunk_text("a b c d e f", size=4, overlap=2) == ["a b c d", "c d e f"]


def test_empty_text_returns_no_chunks():
    assert chunk_text("") == []


def test_overlap_must_be_smaller_than_size():
    with pytest.raises(ValueError):
        chunk_text("a b c", size=4, overlap=4)
