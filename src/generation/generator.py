"""Answer generation with Qwen/Qwen3-0.6B."""


class Generator:
    """Loads the model once and generates answers."""

    def __init__(self, model_name: str = "Qwen/Qwen3-0.6B") -> None:
        """Remember the model name (load lazily to keep startup fast).

        Args:
            model_name: Hugging Face model id.
        """
        self.model_name = model_name

    def generate(self, prompt: str, max_new_tokens: int = 256) -> str:
        """Generate an answer for ``prompt``.

        Args:
            prompt: Prompt built by ``build_prompt``.
            max_new_tokens: Generation limit.

        Returns:
            The answer text.
        """
        # TODO: transformers pipeline, CPU friendly, strip thinking output
        raise NotImplementedError
