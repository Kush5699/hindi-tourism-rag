#!/usr/bin/env python3
"""Compare sparse BM25-family retrievers across the saved Hindi chunk sets.

This script uses only the Python standard library. It ranks chunks using only
the Hindi query text. Source evidence is consulted after ranking to calculate
provisional evidence-overlap metrics and to prepare a human judgment pool.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
import time
import unicodedata
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CHUNK_ROOT = ROOT / "results" / "chunking"
DEFAULT_EVALUATION_FILE = ROOT / "data" / "evaluation" / "queries_with_answers.jsonl"
DEFAULT_OUTPUT_ROOT = ROOT / "results" / "sparse"

STRATEGY_ORDER = (
    "overlap_line_w4_o1",
    "overlap_word_w120_o24",
    "topic_texttiling_style",
    "topic_c99_style",
    "topic_semantic_breakpoint",
    "topic_summary_guided_proxy",
    "hicunk_inspired_hierarchical_topic_linked",
)

K1 = 1.5
B = 0.75
OKAPI_EPSILON = 0.25
BM25L_DELTA = 0.5
BM25PLUS_DELTA = 1.0
DEFAULT_CUTOFFS = (1, 3, 5, 10)


@dataclass(frozen=True)
class RankedItem:
    doc_index: int
    score: float


class BM25Index:
    """Small in-memory inverted index implementing three BM25 variants."""

    def __init__(self, chunks: list[dict[str, Any]]) -> None:
        self.chunks = chunks
        self.doc_count = len(chunks)
        self.term_frequencies: list[Counter[str]] = []
        self.document_lengths: list[int] = []
        self.postings: dict[str, list[tuple[int, int]]] = defaultdict(list)
        self.document_frequencies: Counter[str] = Counter()

        for doc_index, chunk in enumerate(chunks):
            tokens = tokenize_hindi_text(str(chunk.get("text", "")))
            frequencies = Counter(tokens)
            self.term_frequencies.append(frequencies)
            self.document_lengths.append(len(tokens))
            for term, frequency in frequencies.items():
                self.document_frequencies[term] += 1
                self.postings[term].append((doc_index, frequency))

        self.average_document_length = (
            sum(self.document_lengths) / self.doc_count if self.doc_count else 0.0
        )
        raw_okapi_idfs = [self._raw_okapi_idf(df) for df in self.document_frequencies.values()]
        self.average_okapi_idf = (
            sum(raw_okapi_idfs) / len(raw_okapi_idfs) if raw_okapi_idfs else 0.0
        )

    def _raw_okapi_idf(self, document_frequency: int) -> float:
        return math.log(
            (self.doc_count - document_frequency + 0.5)
            / (document_frequency + 0.5)
        )

    def _length_normalizer(self, doc_index: int) -> float:
        if self.average_document_length <= 0.0:
            return 1.0
        return 1.0 - B + B * self.document_lengths[doc_index] / self.average_document_length

    def rank(self, query_text: str, model: str, limit: int) -> list[RankedItem]:
        # Repeated query words do not receive extra weight in this baseline.
        query_terms = list(dict.fromkeys(tokenize_hindi_text(query_text)))
        scores: dict[int, float] = defaultdict(float)

        for term in query_terms:
            term_postings = self.postings.get(term)
            if not term_postings:
                continue

            df = self.document_frequencies[term]
            if model == "okapi":
                idf = self._raw_okapi_idf(df)
                if idf <= 0.0:
                    idf = OKAPI_EPSILON * self.average_okapi_idf
            elif model == "bm25l":
                idf = math.log((self.doc_count + 1.0) / (df + 0.5))
            elif model == "bm25plus":
                idf = math.log((self.doc_count + 1.0) / df)
            else:
                raise ValueError(f"Unknown BM25 model: {model}")

            for doc_index, term_frequency in term_postings:
                norm = self._length_normalizer(doc_index)
                if model == "okapi":
                    denominator = term_frequency + K1 * norm
                    contribution = idf * term_frequency * (K1 + 1.0) / denominator
                elif model == "bm25l":
                    normalized_tf = term_frequency / norm
                    contribution = (
                        idf
                        * (K1 + 1.0)
                        * (normalized_tf + BM25L_DELTA)
                        / (K1 + normalized_tf + BM25L_DELTA)
                    )
                else:  # BM25+
                    denominator = term_frequency + K1 * norm
                    contribution = idf * (
                        BM25PLUS_DELTA
                        + term_frequency * (K1 + 1.0) / denominator
                    )
                scores[doc_index] += contribution

        ranked = [RankedItem(index, score) for index, score in scores.items()]
        ranked.sort(key=lambda item: (-item.score, str(self.chunks[item.doc_index].get("chunk_id", ""))))
        return ranked[:limit]


def tokenize_hindi_text(text: str) -> list[str]:
    """Keep contiguous Unicode letters, combining marks, and numbers as terms."""
    normalized = unicodedata.normalize("NFC", text).casefold()
    tokens: list[str] = []
    current: list[str] = []

    for character in normalized:
        category = unicodedata.category(character)
        if category[0] in {"L", "M", "N"}:
            current.append(character)
        elif current:
            tokens.append("".join(current))
            current.clear()
    if current:
        tokens.append("".join(current))
    return tokens


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            if not line.strip():
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"Invalid JSONL at {path}:{line_number}: {exc}") from exc
            if not isinstance(row, dict):
                raise ValueError(f"Expected an object at {path}:{line_number}")
            rows.append(row)
    return rows


def latest_chunks_file(strategy_dir: Path) -> Path:
    candidates = [
        run_dir / "chunks.json"
        for run_dir in strategy_dir.iterdir()
        if run_dir.is_dir() and (run_dir / "chunks.json").is_file()
    ]
    if not candidates:
        raise FileNotFoundError(f"No run directory containing chunks.json under {strategy_dir}")
    # Chunk run IDs are sortable timestamps (YYYYMMDD_HHMMSS style).
    return sorted(candidates, key=lambda path: path.parent.name, reverse=True)[0]


def load_chunks(path: Path, expected_strategy: str) -> list[dict[str, Any]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    chunks = payload.get("chunks")
    if not isinstance(chunks, list) or not chunks:
        raise ValueError(f"No chunk list found in {path}")

    normalized: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    for index, raw_chunk in enumerate(chunks, start=1):
        if not isinstance(raw_chunk, dict):
            raise ValueError(f"Chunk {index} in {path} is not an object")
        chunk = dict(raw_chunk)
        chunk_id = str(chunk.get("chunk_id") or f"{expected_strategy}:{index:05d}")
        text = chunk.get("text")
        if not isinstance(text, str) or not text.strip():
            raise ValueError(f"Chunk {chunk_id} in {path} has no text")
        if chunk_id in seen_ids:
            raise ValueError(f"Duplicate chunk_id {chunk_id!r} in {path}")
        seen_ids.add(chunk_id)
        chunk["chunk_id"] = chunk_id
        chunk["chunking_strategy"] = expected_strategy
        if not isinstance(chunk.get("source_spans"), list):
            chunk["source_spans"] = []
        normalized.append(chunk)
    return normalized


def source_lines(spans: Iterable[dict[str, Any]]) -> set[tuple[str, int]]:
    lines: set[tuple[str, int]] = set()
    for span in spans:
        filename = span.get("source_file")
        start = span.get("line_start")
        end = span.get("line_end")
        if not filename or type(start) is not int or type(end) is not int or start < 1 or end < start:
            raise ValueError(f"Invalid source line range: {span!r}")
        lines.update((str(filename), line_number) for line_number in range(start, end + 1))
    return lines


def evidence_lines(query: dict[str, Any]) -> set[tuple[str, int]]:
    return source_lines(query.get("evidence") or [])


def evidence_overlap_lines(chunk: dict[str, Any], gold_lines: set[tuple[str, int]]) -> set[tuple[str, int]]:
    if not gold_lines:
        return set()
    return source_lines(chunk.get("source_spans") or []) & gold_lines


def metric_at_k(
    ranked_docs: list[dict[str, Any]],
    gold_lines: set[tuple[str, int]],
    cutoff: int,
) -> dict[str, float]:
    selected = ranked_docs[:cutoff]
    covered: set[tuple[str, int]] = set()
    first_relevant_rank: int | None = None

    for rank, chunk in enumerate(selected, start=1):
        overlap = evidence_overlap_lines(chunk, gold_lines)
        if overlap and first_relevant_rank is None:
            first_relevant_rank = rank
        covered.update(overlap)

    fraction = len(covered) / len(gold_lines) if gold_lines else 0.0
    return {
        "evidence_hit": float(bool(covered)),
        "evidence_line_recall": fraction,
        "complete_evidence": float(bool(gold_lines) and covered >= gold_lines),
        "mrr": 1.0 / first_relevant_rank if first_relevant_rank else 0.0,
    }


def source_summary(chunk: dict[str, Any]) -> str:
    parts: list[str] = []
    for span in chunk.get("source_spans") or []:
        filename = span.get("source_file", "")
        start = span.get("line_start", "?")
        end = span.get("line_end", "?")
        parts.append(f"{filename}:L{start}-L{end}")
    return "; ".join(parts)


def write_csv(path: Path, rows: list[dict[str, Any]], fieldnames: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def compact_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def aggregate_metrics(rows: list[dict[str, Any]], group_fields: tuple[str, ...] = ()) -> list[dict[str, Any]]:
    grouped: dict[tuple[Any, ...], list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        key = tuple(row.get(field) for field in group_fields)
        grouped[key].append(row)

    output: list[dict[str, Any]] = []
    metric_names = [
        key
        for key in rows[0]
        if key.startswith(("evidence_hit@", "evidence_line_recall@", "complete_evidence@", "mrr@"))
    ] if rows else []
    for key, group_rows in grouped.items():
        result = {field: value for field, value in zip(group_fields, key)}
        result["query_count"] = len(group_rows)
        for metric_name in metric_names:
            result[metric_name] = sum(float(row[metric_name]) for row in group_rows) / len(group_rows)
        output.append(result)
    return output


def make_cutoffs(top_k: int) -> tuple[int, ...]:
    cutoffs = tuple(k for k in DEFAULT_CUTOFFS if k <= top_k)
    if not cutoffs or cutoffs[-1] != top_k:
        cutoffs = tuple(sorted(set(cutoffs + (top_k,))))
    return cutoffs


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run Okapi BM25, BM25L, and BM25+ over the latest saved Hindi chunk sets."
    )
    parser.add_argument("--chunk-root", type=Path, default=DEFAULT_CHUNK_ROOT)
    parser.add_argument("--evaluation-file", type=Path, default=DEFAULT_EVALUATION_FILE)
    parser.add_argument("--output-root", type=Path, default=DEFAULT_OUTPUT_ROOT)
    parser.add_argument("--top-k", type=int, default=10, help="Rank and report this many chunks per query.")
    parser.add_argument("--pool-k", type=int, default=10, help="Pool this many candidates per ranker for human grading.")
    parser.add_argument(
        "--strategy",
        action="append",
        choices=(*STRATEGY_ORDER, "destination_topic_rules", "destination_topic_hiner", "destination_topic_hiner_focus", "manual_destination_topic"),
        help="Run one strategy (repeat the option for several). Defaults to all seven.",
    )
    args = parser.parse_args()

    if args.top_k < 1 or args.pool_k < 1:
        parser.error("--top-k and --pool-k must be positive integers")
    if not args.evaluation_file.is_file():
        parser.error(f"Evaluation file not found: {args.evaluation_file}")
    if not args.chunk_root.is_dir():
        parser.error(f"Chunk output directory not found: {args.chunk_root}")

    selected_strategies = args.strategy or list(STRATEGY_ORDER)
    run_id = datetime.now().astimezone().strftime("%Y%m%d_%H%M%S_%f")
    output_dir = args.output_root / run_id
    output_dir.mkdir(parents=True, exist_ok=False)

    start_time = time.perf_counter()
    print("=" * 76)
    print("HINDI TOURISM - SPARSE RETRIEVAL BENCHMARK")
    print("=" * 76)
    print(f"Run ID: {run_id}")
    print(f"Chunk source: {args.chunk_root}")
    print(f"Evaluation questions: {args.evaluation_file}")
    print(f"Output directory: {output_dir}")
    print("Rankers: Okapi BM25, BM25L, BM25+")
    print("Analyzer: Unicode NFC; contiguous letters/marks/numbers; no stemming or stopword removal")
    print("GPU: not used (sparse retrieval is CPU-based)")

    print("\n[1/4] Loading Hindi evaluation questions...")
    queries = load_jsonl(args.evaluation_file)
    query_ids = [str(query.get("query_id", "")) for query in queries]
    if any(not query_id for query_id in query_ids) or len(set(query_ids)) != len(query_ids):
        raise ValueError("Every evaluation record must have a unique, non-empty query_id")
    non_hindi = [query_id for query_id, query in zip(query_ids, queries) if query.get("language") != "hi"]
    if non_hindi:
        raise ValueError(f"Expected Hindi-only queries; non-Hindi records: {', '.join(non_hindi[:10])}")
    answerability_counts = Counter(str(query.get("answerability", "unspecified")) for query in queries)
    answerable_queries = [query for query in queries if query.get("answerability") == "answerable"]
    for query in answerable_queries:
        if not evidence_lines(query):
            raise ValueError(f"Missing evidence for answerable query {query['query_id']}")
    print(f"  Loaded {len(queries)} Hindi queries: " + ", ".join(f"{key}={value}" for key, value in sorted(answerability_counts.items())))
    print(f"  Evidence metrics will use {len(answerable_queries)} answerable queries; other cases remain in retrieval outputs.")

    print("\n[2/4] Resolving chunking strategy inputs...")
    input_paths: dict[str, Path] = {}
    for strategy in selected_strategies:
        input_path = latest_chunks_file(args.chunk_root / strategy)
        input_paths[strategy] = input_path
        print(f"  {strategy}: {input_path.parent.name} ({input_path})")

    print("\n[3/4] Building sparse indexes and ranking queries...")
    ranker_names = ("okapi", "bm25l", "bm25plus")
    retrieval_depth = max(args.top_k, args.pool_k, 3)
    metrics_rows: list[dict[str, Any]] = []
    per_query_metric_rows: list[dict[str, Any]] = []
    ranked_rows: list[dict[str, Any]] = []
    answerability_rows: list[dict[str, Any]] = []
    judgment_pool: dict[tuple[str, str, str], dict[str, Any]] = {}
    chunk_counts: dict[str, int] = {}

    for strategy_number, strategy in enumerate(selected_strategies, start=1):
        chunks = load_chunks(input_paths[strategy], strategy)
        chunk_counts[strategy] = len(chunks)
        print(f"  [{strategy_number}/{len(selected_strategies)}] {strategy}: indexing {len(chunks):,} chunks")
        index = BM25Index(chunks)
        if not index.postings:
            raise ValueError(f"No indexable terms in chunk set {strategy}")
        print(
            f"      Indexed {len(index.postings):,} unique terms; average chunk length "
            f"{index.average_document_length:.1f} tokens."
        )

        query_metric_records: list[dict[str, Any]] = []
        for model in ranker_names:
            print(f"      Ranking {len(queries)} questions with {model}...")
            model_query_metrics: list[dict[str, Any]] = []
            for query in queries:
                query_id = str(query["query_id"])
                ranked = index.rank(str(query.get("query", "")), model, retrieval_depth)
                ranked_chunks = [chunks[item.doc_index] for item in ranked]
                gold = evidence_lines(query) if query.get("answerability") == "answerable" else set()

                for rank, (item, chunk) in enumerate(zip(ranked, ranked_chunks), start=1):
                    overlap = evidence_overlap_lines(chunk, gold)
                    if rank <= args.top_k:
                        ranked_rows.append(
                            {
                                "query_id": query_id,
                                "query": query.get("query", ""),
                                "answerability": query.get("answerability", ""),
                                "set": query.get("set", ""),
                                "category": query.get("category", ""),
                                "chunking_strategy": strategy,
                                "chunk_id": chunk["chunk_id"],
                                "ranker": model,
                                "rank": rank,
                                "score": f"{item.score:.10f}",
                                "silver_evidence_overlap": bool(overlap),
                                "overlapping_evidence_lines": len(overlap),
                                "source_spans": source_summary(chunk),
                                "chunk_text": chunk.get("text", ""),
                            }
                        )

                    if rank <= args.pool_k:
                        key = (query_id, strategy, str(chunk["chunk_id"]))
                        candidate = judgment_pool.setdefault(
                            key,
                            {
                                "query_id": query_id,
                                "query": query.get("query", ""),
                                "answerability": query.get("answerability", ""),
                                "set": query.get("set", ""),
                                "category": query.get("category", ""),
                                "chunking_strategy": strategy,
                                "chunk_id": chunk["chunk_id"],
                                "source_spans": source_summary(chunk),
                                "chunk_text": chunk.get("text", ""),
                                "silver_evidence_overlap": bool(overlap),
                                "overlapping_evidence_lines": len(overlap),
                                "relevance_grade_0_to_3": "",
                                "reviewer_notes": "",
                                "okapi_rank": "",
                                "okapi_score": "",
                                "bm25l_rank": "",
                                "bm25l_score": "",
                                "bm25plus_rank": "",
                                "bm25plus_score": "",
                            },
                        )
                        candidate[f"{model}_rank"] = rank
                        candidate[f"{model}_score"] = f"{item.score:.10f}"

                if query.get("answerability") == "answerable":
                    per_query: dict[str, Any] = {
                        "query_id": query_id,
                        "query": query.get("query", ""),
                        "answerability": query.get("answerability", ""),
                        "set": query.get("set", ""),
                        "category": query.get("category", ""),
                        "chunking_strategy": strategy,
                        "ranker": model,
                        "gold_evidence_line_count": len(gold),
                    }
                    for cutoff in make_cutoffs(args.top_k):
                        values = metric_at_k(ranked_chunks, gold, cutoff)
                        for metric_name, metric_value in values.items():
                            per_query[f"{metric_name}@{cutoff}"] = metric_value
                    model_query_metrics.append(per_query)
                    per_query_metric_rows.append(per_query)
                elif query.get("answerability") in {"unanswerable", "needs_clarification"}:
                    for rank, (item, chunk) in enumerate(zip(ranked[:3], ranked_chunks[:3]), start=1):
                        answerability_rows.append(
                            {
                                "query_id": query_id,
                                "query": query.get("query", ""),
                                "expected_answerability": query.get("answerability", ""),
                                "chunking_strategy": strategy,
                                "ranker": model,
                                "rank": rank,
                                "score": f"{item.score:.10f}",
                                "chunk_id": chunk["chunk_id"],
                                "source_spans": source_summary(chunk),
                                "chunk_text": chunk.get("text", ""),
                                "note": "Ranking only; this is not an abstention decision.",
                            }
                        )

            query_metric_records.extend(model_query_metrics)
            summary = aggregate_metrics(model_query_metrics, ("ranker",))
            if summary:
                short_metrics = []
                for cutoff in make_cutoffs(args.top_k):
                    hit = summary[0].get(f"evidence_hit@{cutoff}", 0.0)
                    recall = summary[0].get(f"evidence_line_recall@{cutoff}", 0.0)
                    short_metrics.append(f"hit@{cutoff}={hit:.3f}, line-recall={recall:.3f}")
                print("        " + " | ".join(short_metrics))

        for summary in aggregate_metrics(query_metric_records, ("ranker",)):
            model = str(summary["ranker"])
            params: dict[str, Any] = {"k1": K1, "b": B}
            if model == "okapi":
                params["epsilon"] = OKAPI_EPSILON
            elif model == "bm25l":
                params["delta"] = BM25L_DELTA
            else:
                params["delta"] = BM25PLUS_DELTA
            row: dict[str, Any] = {
                "chunking_strategy": strategy,
                "chunk_run_id": input_paths[strategy].parent.name,
                "ranker": model,
                "chunk_count": len(chunks),
                "total_query_count": len(queries),
                "answerable_query_count": len(query_metric_records) // len(ranker_names),
                **params,
            }
            row.update({key: value for key, value in summary.items() if key != "ranker"})
            metrics_rows.append(row)

    print("\n[4/4] Writing retrieval metrics and review files...")
    cutoff_metrics = [
        f"{name}@{cutoff}"
        for cutoff in make_cutoffs(args.top_k)
        for name in ("evidence_hit", "evidence_line_recall", "complete_evidence", "mrr")
    ]
    metrics_fields = [
        "chunking_strategy", "chunk_run_id", "ranker", "chunk_count",
        "total_query_count", "answerable_query_count", "k1", "b", "epsilon", "delta",
        *cutoff_metrics,
    ]
    write_csv(output_dir / "metrics.csv", metrics_rows, metrics_fields)

    per_query_fields = [
        "query_id", "query", "answerability", "set", "category", "chunking_strategy",
        "ranker", "gold_evidence_line_count", *cutoff_metrics,
    ]
    write_csv(output_dir / "per_query_metrics.csv", per_query_metric_rows, per_query_fields)

    group_rows: list[dict[str, Any]] = []
    for grouping in (("set",), ("category",)):
        for (strategy, ranker), system_rows in _group_system_rows(per_query_metric_rows).items():
            for grouped in aggregate_metrics(system_rows, grouping):
                group_rows.append(
                    {"chunking_strategy": strategy, "ranker": ranker, "group_type": grouping[0], **grouped}
                )
    group_fields = [
        "chunking_strategy", "ranker", "group_type", "set", "category", "query_count", *cutoff_metrics,
    ]
    write_csv(output_dir / "metrics_by_group.csv", group_rows, group_fields)

    ranked_fields = [
        "query_id", "query", "answerability", "set", "category", "chunking_strategy",
        "chunk_id", "ranker", "rank", "score", "silver_evidence_overlap",
        "overlapping_evidence_lines", "source_spans", "chunk_text",
    ]
    write_csv(output_dir / "ranked_results.csv", ranked_rows, ranked_fields)

    judgment_fields = [
        "query_id", "query", "answerability", "set", "category", "chunking_strategy",
        "chunk_id", "source_spans", "chunk_text", "silver_evidence_overlap",
        "overlapping_evidence_lines", "relevance_grade_0_to_3", "reviewer_notes",
        "okapi_rank", "okapi_score", "bm25l_rank", "bm25l_score", "bm25plus_rank", "bm25plus_score",
    ]
    judgment_rows = sorted(
        judgment_pool.values(),
        key=lambda row: (row["query_id"], row["chunking_strategy"], row["chunk_id"]),
    )
    write_csv(output_dir / "judgment_pool.csv", judgment_rows, judgment_fields)

    answerability_fields = [
        "query_id", "query", "expected_answerability", "chunking_strategy", "ranker",
        "rank", "score", "chunk_id", "source_spans", "chunk_text", "note",
    ]
    write_csv(output_dir / "answerability_review.csv", answerability_rows, answerability_fields)

    elapsed = time.perf_counter() - start_time
    summary_payload = {
        "run_id": run_id,
        "created_local": datetime.now().astimezone().isoformat(timespec="seconds"),
        "purpose": "sparse_retrieval_comparison_across_chunking_strategies",
        "corpus_root": str(ROOT / "data" / "corpus" / "tourism_hindi"),
        "evaluation_file": str(args.evaluation_file.resolve()),
        "evaluation_leakage_control": "Only the query field is passed to the ranker; evidence metadata is used after ranking for provisional metrics.",
        "query_count": len(queries),
        "answerability_counts": dict(answerability_counts),
        "evidence_scored_answerable_query_count": len(answerable_queries),
        "chunk_inputs": {
            strategy: {
                "chunks_json": str(input_paths[strategy].resolve()),
                "run_id": input_paths[strategy].parent.name,
                "chunk_count": chunk_counts[strategy],
            }
            for strategy in selected_strategies
        },
        "rankers": ["okapi", "bm25l", "bm25plus"],
        "parameters": {
            "k1": K1,
            "b": B,
            "okapi_epsilon": OKAPI_EPSILON,
            "bm25l_delta": BM25L_DELTA,
            "bm25plus_delta": BM25PLUS_DELTA,
        },
        "analyzer": {
            "unicode_normalization": "NFC",
            "token_definition": "contiguous Unicode letters, combining marks, or numbers",
            "query_term_frequency": "repeated query terms deduplicated",
            "stopword_removal": False,
            "stemming": False,
        },
        "cutoffs": list(make_cutoffs(args.top_k)),
        "ranked_results_depth": args.top_k,
        "human_judgment_pool_depth_per_ranker": args.pool_k,
        "metrics_note": (
            "Evidence hit, evidence-line recall, complete-evidence coverage, and MRR are silver evidence-overlap proxies. "
            "Evidence annotations are not exhaustive relevance judgments; formal Precision and nDCG are not reported."
        ),
        "human_judgment_pool_rows": len(judgment_rows),
        "outputs": [
            "metrics.csv",
            "metrics_by_group.csv",
            "per_query_metrics.csv",
            "ranked_results.csv",
            "judgment_pool.csv",
            "answerability_review.csv",
            "run_summary.json",
        ],
        "elapsed_seconds": round(elapsed, 3),
    }
    (output_dir / "run_summary.json").write_text(
        json.dumps(summary_payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    print(f"  Systems evaluated: {len(selected_strategies)} chunk sets x 3 rankers = {len(metrics_rows)} runs")
    print(f"  Ranked result rows: {len(ranked_rows):,}")
    print(f"  Human judgment pool: {len(judgment_rows):,} unique query/chunk candidates")
    print(f"  Elapsed: {elapsed:.1f} seconds")
    print(f"\nCompleted. Review the outputs in:\n  {output_dir}")
    print("Formal Precision/nDCG are intentionally omitted until the pooled judgments are reviewed.")
    return 0


def _group_system_rows(
    rows: list[dict[str, Any]],
) -> dict[tuple[str, str], list[dict[str, Any]]]:
    grouped: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        grouped[(str(row["chunking_strategy"]), str(row["ranker"]))].append(row)
    return grouped


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(2)
