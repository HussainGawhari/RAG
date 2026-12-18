"""Prompt construction within the model's token budget."""

from typing import List


def build_prompt(question: str, contexts: List[str]) -> str:
    """Build the prompt sent to the model.

    Ask for answers grounded only in the context, and keep the total
    size inside the token budget.

    Args:
        question: The user question.
        contexts: Text of the retrieved snippets, best first.

    Returns:
        The final prompt string.
    """
    # TODO
    raise NotImplementedError
