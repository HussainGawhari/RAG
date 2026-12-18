"""Chunking strategy for Python source files."""

from typing import List

from src.models import Chunk


def chunk_python(
    file_path: str, text: str, max_chunk_size: int
) -> List[Chunk]:
    """Split Python source into chunks of at most ``max_chunk_size``.

    Ideas: split on top-level definitions (functions, classes), then
    fall back to lines when a definition is too long.

    Args:
        file_path: Path exactly as in the corpus.
        text: Full, unmodified file content.
        max_chunk_size: Hard limit on chunk length in characters.

    Returns:
        Chunks whose offsets index into ``text``.
    """
    # TODO
    raise NotImplementedError
