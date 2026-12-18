"""Tokenization used for both indexing and queries."""

from typing import List


def tokenize(text: str) -> List[str]:
    """Turn text into index terms.

    Think about identifiers: keep the full name (``max_num_seqs``) and
    also its parts (``max``, ``num``, ``seqs``; camelCase too), lowercase,
    and maybe drop stop words.

    Args:
        text: Raw text or query.

    Returns:
        List of terms.
    """
    # TODO
    raise NotImplementedError
