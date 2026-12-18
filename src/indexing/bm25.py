"""Lexical index (BM25 or TF-IDF, your choice)."""

from typing import List, Tuple

from src.models import Chunk


class LexicalIndex:
    """Searchable index over chunks, persisted under data/processed/."""

    def __init__(self) -> None:
        """Create an empty index."""
        self.chunks: List[Chunk] = []

    def build(self, chunks: List[Chunk]) -> None:
        """Build the index from chunks.

        Args:
            chunks: All chunks of the corpus.
        """
        # TODO: tokenize, compute term statistics
        raise NotImplementedError

    def save(self, processed_dir: str) -> None:
        """Persist the index.

        Args:
            processed_dir: Output directory.
        """
        # TODO
        raise NotImplementedError

    @classmethod
    def load(cls, processed_dir: str) -> "LexicalIndex":
        """Load a persisted index.

        Args:
            processed_dir: Directory holding the index.

        Returns:
            The loaded index.
        """
        # TODO: handle a missing index gracefully
        raise NotImplementedError

    def search(self, query: str, k: int) -> List[Tuple[Chunk, float]]:
        """Return the top-k chunks with their scores.

        Args:
            query: The question.
            k: Number of results.

        Returns:
            (chunk, score) pairs, best first.
        """
        # TODO
        raise NotImplementedError
