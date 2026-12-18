"""Discover and read the corpus files."""

from pathlib import Path
from typing import List


def list_corpus_files(raw_dir: str) -> List[Path]:
    """Return the useful files (e.g. .py and .md) under ``raw_dir``.

    Args:
        raw_dir: Root directory of the corpus.

    Returns:
        Sorted list of files to index. Keep paths relative to the project
        root so they match the corpus path exactly
        (e.g. ``data/raw/vllm-0.10.1/docs/features/lora.md``).
    """
    # TODO: walk the tree, filter extensions, skip junk
    raise NotImplementedError


def read_text(path: Path) -> str:
    """Read a file as text without altering it.

    Character offsets must refer to this exact string.

    Args:
        path: File to read.

    Returns:
        The file content.
    """
    # TODO: use a context manager, handle decoding errors
    raise NotImplementedError
