"""Command-line interface (one method per command).

Rules from the subject:
- every input/output path is a CLI argument, never hard-coded
- degenerate input (empty query, k=0, missing file, malformed JSON)
  must be handled gracefully, with no unhandled traceback
- use tqdm for long operations
"""

from typing import Optional


class RagCli:
    """Commands exposed via Fire."""

    def index(
        self,
        max_chunk_size: int = 2000,
        raw_dir: str = "data/raw",
        processed_dir: str = "data/processed",
    ) -> None:
        """Chunk every file in ``raw_dir`` and persist the index.

        Args:
            max_chunk_size: Maximum chunk length in characters (<= 2000).
            raw_dir: Directory holding the corpus.
            processed_dir: Directory where the index is saved.
        """
        # TODO: loader -> chunkers -> tokenizer -> BM25 index -> save
        raise NotImplementedError("index: not implemented yet")

    def search(
        self,
        query: str,
        k: int = 10,
        processed_dir: str = "data/processed",
    ) -> None:
        """Print the top-k sources for a single query.

        Args:
            query: The question.
            k: Number of sources to return.
            processed_dir: Directory holding the index.
        """
        # TODO: load index, retrieve, print "path [first:last]" lines
        raise NotImplementedError("search: not implemented yet")

    def search_dataset(
        self,
        dataset_path: str,
        k: int = 10,
        save_directory: str = "data/output/search_results",
        processed_dir: str = "data/processed",
    ) -> None:
        """Run retrieval over a dataset and write StudentSearchResults.

        Args:
            dataset_path: JSON dataset of questions.
            k: Number of sources per question.
            save_directory: Output directory (scope it by dataset).
            processed_dir: Directory holding the index.
        """
        # TODO: parse RagDataset, retrieve per question, save JSON
        raise NotImplementedError("search_dataset: not implemented yet")

    def answer(
        self,
        query: str,
        k: int = 10,
        processed_dir: str = "data/processed",
        model_name: str = "Qwen/Qwen3-0.6B",
    ) -> None:
        """Answer a single query using the retrieved context.

        Args:
            query: The question.
            k: Number of sources used as context.
            processed_dir: Directory holding the index.
            model_name: Generation model.
        """
        # TODO: retrieve, build prompt, generate, print answer
        raise NotImplementedError("answer: not implemented yet")

    def answer_dataset(
        self,
        student_search_results_path: str,
        save_directory: str = "data/output/search_results_and_answer",
        model_name: str = "Qwen/Qwen3-0.6B",
    ) -> None:
        """Generate answers and write StudentSearchResultsAndAnswer.

        Args:
            student_search_results_path: JSON from ``search_dataset``.
            save_directory: Output directory (scope it by dataset).
            model_name: Generation model.
        """
        # TODO: load results, read source text, generate, save JSON
        raise NotImplementedError("answer_dataset: not implemented yet")

    def evaluate(
        self,
        student_search_results_path: str,
        dataset_path: str,
        ks: Optional[str] = None,
    ) -> None:
        """Report your own recall@k against a ground-truth dataset.

        Args:
            student_search_results_path: JSON from ``search_dataset``.
            dataset_path: AnsweredQuestions dataset (ground truth).
            ks: Optional list of k values, e.g. "1,3,5,10".
        """
        # TODO: use src.evaluation.recall (IoU > 0.05, same file)
        raise NotImplementedError("evaluate: not implemented yet")
