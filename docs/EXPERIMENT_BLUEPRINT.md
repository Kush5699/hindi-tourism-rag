# Hindi Tourism RAG: Experiment Blueprint

## Goal and current stage

Build a Hindi question-answering RAG system grounded in the tourism corpus. The current stage is **sparse retrieval**: compare BM25-family rankers across the seven saved chunking strategies. Dense retrieval comes after the sparse experiments; hybrid retrieval and generation remain later stages.

The corpus contains 60 consecutive text slices rather than 60 self-contained articles. Chunk outputs preserve source filenames and physical line ranges. The hierarchical topic-linked output is heuristic and still has unresolved destination candidates; it is an experimental chunker, not a verified destination graph.

## Workflow

```mermaid
flowchart TD
    A[60 Hindi corpus files] --> B[Seven saved chunking strategies]
    B --> C[Manual chunk review]
    C --> D[Okapi BM25 / BM25L / BM25+]
    E[150 Hindi queries + source evidence] --> D
    D --> F[Evidence-overlap metrics + pooled judgments]
    F --> G[Human relevance grades and error review]
    G --> H[Dense retrieval experiments]
    H --> I[Hybrid retrieval and reranking]
    I --> J[Answer generation with citations]
    J --> K[Frontend]
```

## Experiment sequence

| Stage | Scope | Status |
|---|---|---|
| 0. Chunking | Two overlapping baselines, four topic-boundary methods, and one hierarchical topic-linked method | Outputs generated and manually reviewed |
| 1. Sparse retrieval | Okapi BM25, BM25L, and BM25+ across the saved chunk sets | Implemented by `src/retrieval/run_sparse_benchmark.py` |
| 2. Judgment review | Review pooled candidates and add graded relevance labels | Next evaluation refinement |
| 3. Dense retrieval | Compare Hindi/multilingual embedding models using the same questions and evidence setup | Later stage |
| 4. Hybrid retrieval | Fuse the strongest sparse and dense runs, beginning with RRF | Later stage |
| 5. Generation | Use fixed retrieved passages; measure correctness, faithfulness, and citations | Later stage |
| 6. Frontend | Build after retrieval and answer behavior are selected | Later stage |

## Sparse benchmark implementation

Run from the project root:

```powershell
python src/retrieval/run_sparse_benchmark.py
```

The script finds the newest saved chunk JSON for each of these strategies:

1. `overlap_line_w4_o1`
2. `overlap_word_w120_o24`
3. `topic_texttiling_style`
4. `topic_c99_style`
5. `topic_semantic_breakpoint`
6. `topic_summary_guided_proxy`
7. `hicunk_inspired_hierarchical_topic_linked`

It compares all three rankers with the same parameters and analyzer. Default BM25 settings are `k1=1.5`, `b=0.75`, Okapi `epsilon=0.25`, BM25L `delta=0.5`, and BM25+ `delta=1.0`. Hindi-safe tokenization applies Unicode NFC normalization and retains contiguous Unicode letters, combining marks, and numbers. The baseline removes neither stopwords nor suffixes. No GPU or vector database is used.

The script passes only each question's `query` text to the ranker. The source evidence is used after ranking to calculate metrics and mark evidence overlap. It writes a new run directory under `results/sparse/<run_id>/`, preserving older runs.

## Evaluation and interpretation

The current evaluation set has 150 Hindi questions: 139 answerable, one needing clarification, and ten unanswerable. The answerable questions have draft source evidence, but those annotations are not exhaustive and still need independent semantic review. The script reports provisional evidence-overlap measures:

- **Evidence hit@k:** at least one source line from known evidence appears among the top-k chunks.
- **Evidence-line recall@k:** fraction of annotated source lines covered by the top-k chunks.
- **Complete-evidence@k:** all annotated evidence lines appear in the top-k chunks.
- **MRR@k:** reciprocal rank of the first chunk overlapping known evidence.

These are silver evidence-retrieval proxies. They do **not** mean that every returned non-evidence chunk is irrelevant. The script therefore does not report formal Precision or nDCG. It pools top candidates from all sparse variants in `judgment_pool.csv` with blank grade and reviewer-note columns. Review that pool, add graded relevance (for example 0–3), and then compute formal Precision/nDCG from the reviewed judgments. The file also includes the source evidence-overlap flag as a review aid, not as a substitute for the human grade.

Clarification and unanswerable questions appear in `answerability_review.csv` so their retrieved passages can be inspected. This baseline does not make an abstention decision or tune an abstention threshold.

For fair comparisons, keep questions, tokenizer, ranker parameters, evaluation cutoffs, and chunk source runs fixed. Inspect per-query metrics and the ranked results before deciding which chunking strategy or ranker advances. Do not index `data/evaluation/`; it contains answers and evidence annotations.

## Dense and later experiments

After sparse results and relevance judgments are reviewed, shortlist dense encoders from Hindi and multilingual retrieval evaluations, then test them on this tourism corpus. Keep the query set and evidence setup fixed. Hybrid retrieval should follow dense evaluation, beginning with rank fusion such as Reciprocal Rank Fusion (RRF). Reranking and generation come after those comparisons; the frontend is last.

Research references for later stages:

- Acharya et al., [Hindi-BEIR and NLLB-E5 (NAACL 2025)](https://aclanthology.org/2025.naacl-long.220/) — Hindi retrieval benchmark and cross-domain comparisons.
- Cormack et al., [Reciprocal Rank Fusion (SIGIR 2009)](https://doi.org/10.1145/1571941.1572114) — rank-based fusion baseline.
- [MTEB Leaderboard](https://huggingface.co/spaces/mteb/leaderboard) — model shortlist source; in-domain tourism evaluation is still required.
- Sarthi et al., [RAPTOR (ICLR 2024)](https://proceedings.iclr.cc/paper_files/paper/2024/hash/8a2acd174940dbca361a6398a4f9df91-Abstract-Conference.html) — hierarchical retrieval for broader questions.
- [GraphRAG: From Local to Global](https://arxiv.org/abs/2404.16130) — graph retrieval for later broad-corpus questions.
- [SPLADE](https://arxiv.org/abs/2107.05720) — learned sparse retrieval; separate from BM25 and optional for a later branch.
