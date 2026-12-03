# Hindi Tourism RAG Project

## Run the destination and topic benchmark

From a fresh clone, run these commands with Python 3.10 or later. This benchmark uses the standard library and runs on CPU.

```powershell
python src/chunking/run_manual_destination_topic.py
python src/retrieval/run_sparse_benchmark.py --strategy manual_destination_topic
```

The first command uses the [manual boundary annotations](data/corpus/manual_destination_topics.txt) to build the destination and topic passages. It writes `chunks.json`, `chunk_preview.md`, and `graph.json` under `results/chunking/manual_destination_topic/`. The second command prints the path to the timestamped directory containing the retrieval results.

To reproduce the whole-line evidence audit, pass that directory to the audit script:

```powershell
python src/retrieval/audit_sparse_recall.py results/sparse/<run-id> --words 750
```

Generated results are kept locally. The repository includes the source corpus, boundary annotations, evaluation questions, and scripts needed to rebuild this benchmark.

## Current stage: sparse retrieval

The current retrieval milestone compares **Okapi BM25, BM25L, and BM25+**. It ranks 150 Hindi evaluation questions and uses the 139 answerable questions for evidence scoring. The commands below require generated chunk outputs for the selected strategies.

Run the benchmark from the project root:

```powershell
python src/retrieval/run_sparse_benchmark.py
```

The script automatically selects the latest saved `chunks.json` run for each strategy and writes a new timestamped directory under `results/sparse/`. It leaves earlier result directories untouched. The output includes:

- `metrics.csv` — provisional evidence retrieval metrics by chunker and BM25 variant.
- `metrics_by_group.csv` — the same metrics grouped by query set and category.
- `per_query_metrics.csv` — per-question evidence coverage for error analysis.
- `ranked_results.csv` — top-ranked Hindi passages, scores, and source lines.
- `judgment_pool.csv` — pooled candidates with blank relevance-grade and reviewer-note columns.
- `answerability_review.csv` — top results for clarification and unanswerable questions; it does not decide whether to abstain.
- `run_summary.json` — input run IDs, parameters, tokenizer, caveats, and output inventory.

Metrics currently include evidence hit, evidence-line recall, complete-evidence coverage, and MRR at selected cutoffs. The annotated evidence is not exhaustive, so these are **provisional evidence-overlap measures**, not formal Precision or nDCG. Review the pooled candidates and add graded relevance judgments before reporting those metrics.

To run only selected chunkers, repeat `--strategy`:

```powershell
python src/retrieval/run_sparse_benchmark.py --strategy overlap_line_w4_o1 --strategy hicunk_inspired_hierarchical_topic_linked
```

Use `python src/retrieval/run_sparse_benchmark.py --help` to see the available options.

## Experiment order

1. Sparse retrieval: compare BM25 variants over the fixed chunk outputs.
2. Review pooled relevance judgments and analyze sparse retrieval errors.
3. Dense retrieval: compare Hindi and multilingual embedding models with the same queries and evidence labels.
4. Hybrid retrieval, reranking, answer generation, then the frontend.

## Project materials

- `data/corpus/tourism_hindi/` — 60 source text slices in Hindi.
- `data/evaluation/` — Hindi questions, draft answers, and source evidence. Do not index these files as corpus documents.
- `results/chunking/` — versioned outputs for the seven chunking strategies.
- `src/chunking/` — chunk generation scripts.
- `src/retrieval/run_sparse_benchmark.py` — sparse retrieval comparison and evaluation script.
- `docs/EXPERIMENT_BLUEPRINT.md` — experiment design, methodology, and stage boundaries.

Dense and hybrid retrieval are not implemented in the current stage.
