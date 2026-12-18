"""Entry point: ``uv run python -m src <command> [options]``."""

import fire

from src.cli import RagCli


def main() -> None:
    """Expose the CLI commands through Python Fire."""
    fire.Fire(RagCli)


if __name__ == "__main__":
    main()
