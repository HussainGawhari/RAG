"""Your own recall@k (the official one is the moulinette's)."""

from typing import List

from src.models import MinimalSource


def overlap_ratio(a: MinimalSource, b: MinimalSource) -> float:
    """Return the IoU of two source ranges (0 if files differ).

    Args:
        a: First source.
        b: Second source.

    Returns:
        Intersection over union of the character ranges.
    """
    if a.file_path != b.file_path:
        return 0.0
    start = max(a.first_character_index, b.first_character_index)
    end = min(a.last_character_index, b.last_character_index)
    inter = max(0, end - start)
    union = (
        (a.last_character_index - a.first_character_index)
        + (b.last_character_index - b.first_character_index)
        - inter
    )
    return inter / union if union > 0 else 0.0


def recall_at_k(
    retrieved: List[MinimalSource],
    expected: List[MinimalSource],
    k: int,
    threshold: float = 0.05,
) -> float:
    """Share of expected sources found in the top-k retrieved.

    Args:
        retrieved: Ranked retrieved sources.
        expected: Ground-truth sources.
        k: Cut-off.
        threshold: Minimum IoU to count as found.

    Returns:
        Recall in [0, 1].
    """
    # TODO: check against the subject's definition, then use it
    if not expected:
        return 0.0
    found = sum(
        1
        for exp in expected
        if any(overlap_ratio(r, exp) > threshold for r in retrieved[:k])
    )
    return found / len(expected)
