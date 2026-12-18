"""Query -> top-k source locations."""

from typing import List

from src.indexing.bm25 import LexicalIndex
from src.models import MinimalSource


class Retriever:
    """Wraps the index and returns ``MinimalSource`` results."""

    def __init__(self, index: LexicalIndex) -> None:
        """Store the index.

        Args:
            index: A built or loaded index.
        """
        self.index = index

    def retrieve(self, query: str, k: int) -> List[MinimalSource]:
        """Return the top-k sources (each at most 2000 characters).

        Args:
            query: The question (handle empty or nonsensical input).
            k: Number of sources (handle k=0).

        Returns:
            Ranked sources.
        """
        # TODO
        raise NotImplementedError
