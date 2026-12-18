"""Chunking strategy for Markdown and plain text files."""

from typing import List

from src.models import Chunk


def chunk_text(
    file_path: str, text: str, max_chunk_size: int
) -> List[Chunk]:
    """Split Markdown/text into chunks of at most ``max_chunk_size``.

    Ideas: split on headings, then paragraphs, then sentences.

    Args:
        file_path: Path exactly as in the corpus.
        text: Full, unmodified file content.
        max_chunk_size: Hard limit on chunk length in characters.

    Returns:
        Chunks whose offsets index into ``text``.
    """
    # TODO
    raise NotImplementedError
