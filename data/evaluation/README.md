# Hindi tourism evaluation set

The query set contains **150 Hindi-only questions**. The original three sample questions and their hints remain at the start of `queries_hindi.txt`.

| Questions | Set | Count |
|---|---|---:|
| Q001–Q003 | Original supplied samples | 3 |
| Q004–Q123 | Two new questions for each of the 60 source files | 120 |
| Q124–Q140 | Multi-document synthesis, comparison, boundary, conflict, and ambiguity challenges | 17 |
| Q141–Q150 | Unanswerable/abstention questions | 10 |

There are 139 answerable questions, one clarification question, and ten unanswerable questions. All query text is in Hindi written in Devanagari.

## Files

- `queries_hindi.txt` — numbered questions with optional source hints. Send only the question text to retrieval.
- `queries_with_answers.jsonl` — question, draft reference answer, evidence spans, categories, expected answerability, and family metadata.
- `answer_key.md` — readable answer/evidence reference.
- `source_annotations.jsonl` — per-file topics, corpus notes, and two question/answer pairs per source file.
- `additional_queries.jsonl` — original-sample, challenge, and unanswerable question annotations.
- `original_samples_hindi.txt` — preserved original three queries and hints.
- `corpus_manifest.json` — source file hashes and corpus metadata.
- `validation_report.json` — structural/provenance checks, not a RAG accuracy score.

## Avoid evaluation leakage

Index only `data/corpus/tourism_hindi/`. Do not index this folder or the root-level outputs: the JSONL and answer key contain reference answers and supporting evidence. At query time, send only each record's `query` field. Do not provide the source hints, evidence, reference answer, answerability, family ID, or category.

## Annotation limits

Reference answers are assistant-curated drafts. Their exact cited quotes and line positions have been checked mechanically, but independent human review of semantic correctness, completeness, ambiguity, and relevance is still pending. The evidence spans are known positive passages, **not exhaustive relevance judgments**. Other corpus passages may be valid evidence.

As a result, a future sparse benchmark should treat evidence-overlap as provisional. For formal Precision/Recall/nDCG, pool candidates from all compared systems, have reviewers label relevance (for example 0–3), include hard negatives and other valid evidence, and document the threshold used for binary metrics. Keep answerable retrieval, clarification, and abstention evaluation separate.

Before final model selection, create a group-aware development/test split. Keep paraphrases, `variant_of` pairs, and related evidence families together. Tune only on development data. No retrieval benchmark or query artifact validation script is currently included; those implementation details belong in the agreed project plan before coding resumes.
