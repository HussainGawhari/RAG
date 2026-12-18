*This project has been created as part of the 42 curriculum by <login1>[, <login2>].*

# RAG against the machine

## Description
TODO: goal of the project and a short overview (RAG over vLLM 0.10.1
with Qwen/Qwen3-0.6B, lexical retrieval, recall@k evaluation).

## Instructions
```
make install
uv run python -m src index --max_chunk_size 2000
uv run python -m src search "How to configure the OpenAI server?" --k 5
```
TODO: full installation and execution notes.

## System architecture
TODO: components (chunkers, index, retriever, generator) and how they interact.

## Chunking strategy
TODO: Python chunking vs Markdown/text chunking.

## Retrieval method
TODO: BM25 or TF-IDF, tokenization, ranking.

## Performance analysis
TODO: recall@1/3/5/10 on docs and code, indexing time, throughput,
effect of --max_chunk_size.

## Design decisions
TODO

## Challenges faced
TODO

## Example usage
TODO

## Resources
TODO: references (docs, articles) and how AI was used (tasks and parts).
