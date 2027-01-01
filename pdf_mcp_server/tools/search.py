from __future__ import annotations

from functools import lru_cache

from pypdf import PdfReader

from . import shared


def chunk_text(text: str, size: int = 200, overlap: int = 40) -> list[str]:
    """Split text into chunks of `size` words that overlap by `overlap` words."""
    if not 0 <= overlap < size:
        raise ValueError("overlap must be at least 0 and smaller than size.")

    words = text.split()
    chunks: list[str] = []
    step = size - overlap
    for start in range(0, len(words), step):
        chunks.append(" ".join(words[start : start + size]))
        if start + size >= len(words):
            break
    return chunks


@lru_cache(maxsize=1)
def _get_model():
    """Load the embedding model once, the first time it is needed."""
    from fastembed import TextEmbedding

    return TextEmbedding("BAAI/bge-small-en-v1.5")


def search_pdfs(query: str, top_k: int = 5) -> list[dict]:
    """Search all workspace PDFs by meaning. Returns passages with file, page and score.

    A higher score means a closer match. Low scores may not be relevant.
    """
    chunks: list[dict] = []
    for path in sorted(shared.WORKSPACE.rglob("*.pdf")):
        name = str(path.relative_to(shared.WORKSPACE))
        for page_number, page in enumerate(PdfReader(path).pages, start=1):
            for text in chunk_text(page.extract_text() or ""):
                chunks.append({"file": name, "page": page_number, "text": text})
    if not chunks:
        return []

    model = _get_model()
    query_vector = next(iter(model.query_embed(query)))
    vectors = model.embed([chunk["text"] for chunk in chunks])
    for chunk, vector in zip(chunks, vectors):
        chunk["score"] = round(float(query_vector @ vector), 3)
    return sorted(chunks, key=lambda c: c["score"], reverse=True)[:top_k]


def register_search_tools(mcp):
    mcp.tool()(search_pdfs)
