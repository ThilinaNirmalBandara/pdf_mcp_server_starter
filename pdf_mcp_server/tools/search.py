from __future__ import annotations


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
