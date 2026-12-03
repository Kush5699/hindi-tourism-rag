"""Create a HiChunk-inspired hierarchical chunking proposal for Hindi tourism.

The method creates semantic topic parents and bounded, source-contiguous child
chunks. It also proposes destination and topic-facet links across distant
parents. Labels and links are heuristic review candidates, not ground truth.
This is an adaptation for inspection, not a reproduction of HiChunk.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from datetime import datetime
import json
import re
import sys
import time
import unicodedata
from pathlib import Path

import run_chunking as base


ROOT = base.ROOT
DEFAULT_OUTPUT = ROOT / "results" / "chunking"
DEFAULT_ALIASES = ROOT / "data" / "corpus" / "destination_aliases.json"
STRATEGY = "hicunk_inspired_hierarchical_topic_linked"

HINDI_WORD_RE = re.compile(r"[\u0900-\u097F]+|[A-Za-z]+|[0-9]+")

TOPIC_FACETS: dict[str, tuple[str, ...]] = {
    "religious_heritage": (
        "मंदिर", "तीर्थ", "पूजा", "दर्शन", "मस्जिद", "गिरजाघर", "जैन", "शिवलिंग",
        "धार्मिक", "देवालय", "मठ", "धाम", "तीर्थयात्रा",
    ),
    "nature_and_wildlife": (
        "वन्यजीव", "अभयारण्य", "राष्ट्रीय उद्यान", "वन", "जंगल", "गुफा", "झरना",
        "घाटी", "नदी", "झील", "समुद्र", "द्वीप", "पहाड़", "पर्वत", "पक्षी", "प्रजाति",
    ),
    "history_and_architecture": (
        "इतिहास", "ऐतिहासिक", "राजा", "राजवंश", "शताब्दी", "स्थापत्य", "पुरातात्विक",
        "निर्माण", "शासक", "अवशेष", "किला", "महल", "वास्तुकला",
    ),
    "access_and_transport": (
        "कैसे पहुँच", "कैसे पहुंच", "पहुँचने", "पहुंचने", "मार्ग", "सड़क", "रेल", "स्टेशन",
        "हवाई", "बस", "किलोमीटर", "दूरी", "यात्रा", "रास्ता", "सवारी",
    ),
    "visitor_information": (
        "समय", "खुला", "खुलने", "टिकट", "प्रवेश", "मौसम", "ठहर", "आवास", "विश्रामगृह",
        "कब जाए", "कब जाएँ", "सुविधा",
    ),
    "markets_food_and_crafts": (
        "बाजार", "बाज़ार", "खरीदारी", "हस्तशिल्प", "दुकान", "वस्तुएँ", "वस्तुएं", "भोजन",
        "व्यंजन", "खानपान", "स्थानीय उत्पाद",
    ),
    "activities_and_events": (
        "मेले", "मेला", "महोत्सव", "उत्सव", "नौकायन", "नौका", "ट्रेकिंग", "पर्व", "आयोजन",
        "स्नान", "शिवरात्रि",
    ),
}


def normalize(value: str) -> str:
    return " ".join(HINDI_WORD_RE.findall(unicodedata.normalize("NFC", value).casefold()))


def read_aliases(path: Path) -> tuple[dict[str, str], str]:
    """Read optional {canonical_name: [surface_forms, ...]} aliases."""
    if not path.exists():
        return {}, "no_alias_file"
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("Destination alias JSON must map canonical names to alias lists")
    aliases: dict[str, str] = {}
    for canonical, variants in payload.items():
        if not isinstance(canonical, str) or not canonical.strip():
            raise ValueError("Each destination alias key must be a non-empty string")
        if isinstance(variants, str):
            variants = [variants]
        if not isinstance(variants, list) or not all(isinstance(item, str) for item in variants):
            raise ValueError(f"Aliases for {canonical!r} must be a list of strings")
        canonical_norm = normalize(canonical)
        aliases[canonical_norm] = canonical.strip()
        for variant in variants:
            if variant.strip():
                aliases[normalize(variant)] = canonical.strip()
    return aliases, "reviewed_alias_file"


def destination_candidates(units: list[base.Unit], aliases: dict[str, str]) -> list[dict]:
    """Resolve destinations only from explicit aliases, never from bare NER guesses."""
    line_support: dict[str, set[int]] = defaultdict(set)
    labels: dict[str, str] = {}
    for unit in units:
        normalized_line = normalize(unit.text)
        padded_line = f" {normalized_line} "
        matched_aliases = [key for key in aliases if key and f" {key} " in padded_line]
        seen_this_line: set[str] = set()
        for alias in matched_aliases:
            canonical = aliases[alias]
            key = normalize(canonical)
            labels[key] = canonical
            seen_this_line.add(key)
        for key in seen_this_line:
            line_support[key].add(unit.index)

    rows = []
    for key, support in line_support.items():
        rows.append({
            "destination_candidate_id": f"dest:{key.replace(' ', '_')}",
            "normalized_candidate": key,
            "label": labels[key],
            "confidence": 1.0,
            "confidence_basis": "explicit_alias_file_match; alias quality depends on human review",
            "mention_count": len(support),
            "supporting_unit_indices": sorted(support),
        })
    return rows


def detect_topic_boundaries(vectors, units: list[base.Unit], percentile: float, min_gap: int) -> tuple[list[int], dict[int, list[str]], dict]:
    """Find semantic valleys and conservative explicit-heading boundaries."""
    import numpy as np

    similarities = np.sum(vectors[:-1] * vectors[1:], axis=1)
    scores = [0.0] + [float(value) for value in similarities] + [0.0]
    semantic = base.local_peak_boundaries(scores, percentile, min_gap, larger_is_boundary=False)
    reasons: dict[int, list[str]] = {boundary: ["low_adjacent_sentence_similarity"] for boundary in semantic}

    explicit = []
    for position, unit in enumerate(units):
        if position == 0:
            continue
        words = unit.text.split()
        normalized = normalize(unit.text)
        # A short, title-like line is a useful boundary cue; ordinary sentence
        # starts are deliberately not treated as headings.
        title_ending = unit.text.rstrip().endswith((":", "—", "–"))
        title_marker = any(marker in normalized for marker in (
            "पर्यटन स्थल", "दर्शनीय स्थल", "कैसे पहुँच", "कैसे पहुंच", "इतिहास", "प्रमुख मंदिर",
            "वन्यजीव अभयारण्य", "राष्ट्रीय उद्यान", "प्रमुख बाजार", "प्रमुख बाज़ार",
        ))
        if len(words) <= 9 and (title_ending or title_marker):
            explicit.append(unit.index - 1)
            reasons.setdefault(unit.index - 1, []).append("title_like_heading_cue")

    # Resolve crowded cuts: heading cues win; otherwise keep the stronger
    # (lower-similarity) semantic valley. Never make file edges special.
    selected: list[int] = []
    for boundary in sorted(reasons):
        if not selected or boundary - selected[-1] >= min_gap:
            selected.append(boundary)
            continue
        previous = selected[-1]
        previous_heading = "title_like_heading_cue" in reasons.get(previous, [])
        current_heading = "title_like_heading_cue" in reasons.get(boundary, [])
        if current_heading and not previous_heading:
            selected[-1] = boundary
        elif current_heading == previous_heading and scores[boundary] < scores[previous]:
            selected[-1] = boundary

    return selected, reasons, {
        "semantic_boundary_method": "adjacent multilingual sentence-embedding cosine valleys",
        "semantic_boundary_percentile": percentile,
        "minimum_distance_between_boundaries_in_lines": min_gap,
        "semantic_boundary_count_before_heading_cues": len(semantic),
        "heading_cue_count_before_deduplication": len(explicit),
        "boundary_count_after_heading_cues_and_spacing": len(selected),
    }


def make_topic_segments(units: list[base.Unit], boundaries: list[int], reasons: dict[int, list[str]], aliases: dict[str, str]) -> list[dict]:
    segments = []
    starts = [0, *boundaries]
    ends = [*boundaries, len(units)]
    for index, (start, end) in enumerate(zip(starts, ends), start=1):
        segment_units = units[start:end]
        if not segment_units:
            continue
        text = base.render_lines(segment_units)
        facet_hits = [
            facet for facet, words in TOPIC_FACETS.items()
            if any(word in text for word in words)
        ]
        keywords = base.topic_keyword_candidates(text, limit=8)
        candidates = destination_candidates(segment_units, aliases)
        candidates.sort(key=lambda item: (item["confidence"], item["mention_count"]), reverse=True)
        best = candidates[0] if candidates and candidates[0]["confidence"] >= 0.55 else None
        segments.append({
            "topic_segment_id": f"topic:{index:05d}",
            "unit_start": segment_units[0].index,
            "unit_end": segment_units[-1].index,
            "source_spans": base.spans_for_lines(segment_units),
            "word_count": len(text.split()),
            "topic_facet_candidates": facet_hits or ["general_or_unresolved"],
            "topic_keyword_candidates": keywords,
            "topic_label_candidate": " / ".join(facet_hits[:3]) if facet_hits else (" / ".join(keywords[:3]) or "unresolved"),
            "topic_label_status": "heuristic_candidate_unreviewed",
            "destination_candidates": candidates[:5],
            "destination_candidate_id": best["destination_candidate_id"] if best else None,
            "destination_label_candidate": best["label"] if best else None,
            "destination_confidence": best["confidence"] if best else None,
            "boundary_before": reasons.get(start, ["stream_start"]),
            "child_chunk_ids": [],
        })
    return segments


def make_leaf_chunks(segments: list[dict], units: list[base.Unit], max_words: int) -> list[dict]:
    if max_words < 1:
        raise ValueError("--max-words must be positive")
    chunks: list[dict] = []
    for segment in segments:
        segment_units = units[segment["unit_start"] - 1:segment["unit_end"]]
        batches: list[list[base.Unit]] = []
        current: list[base.Unit] = []
        current_words = 0
        for unit in segment_units:
            count = len(unit.text.split())
            if current and current_words + count > max_words:
                batches.append(current)
                current, current_words = [], 0
            current.append(unit)
            current_words += count
            if current_words > max_words:
                batches.append(current)
                current, current_words = [], 0
        if current:
            batches.append(current)

        for part_index, batch in enumerate(batches, start=1):
            chunk_number = len(chunks) + 1
            chunk = base.make_chunk(
                strategy=STRATEGY,
                number=chunk_number,
                text=base.render_lines(batch),
                spans=base.spans_for_lines(batch),
                unit_start=batch[0].index,
                unit_end=batch[-1].index,
                topic_segment_index=int(segment["topic_segment_id"].split(":")[1]),
                topic_boundary_before=(segment["boundary_before"] if part_index == 1 else ["soft_size_limit_within_topic_parent"]),
                topic_keywords=segment["topic_keyword_candidates"],
                exceeds_soft_limit=len(base.render_lines(batch).split()) > max_words,
            )
            chunk["chunk_id"] = f"chunk:{chunk_number:05d}"
            chunk["parent_topic_id"] = segment["topic_segment_id"]
            chunk["destination_candidate_id"] = segment["destination_candidate_id"]
            chunk["destination_label_candidate"] = segment["destination_label_candidate"]
            chunk["destination_confidence"] = segment["destination_confidence"]
            chunk["topic_facet_candidates"] = segment["topic_facet_candidates"]
            chunk["topic_label_candidate"] = segment["topic_label_candidate"]
            chunk["label_review_status"] = "heuristic_candidate_unreviewed"
            chunks.append(chunk)
            segment["child_chunk_ids"].append(chunk["chunk_id"])
    return chunks


def make_cross_links(segments: list[dict], candidates: list[dict]) -> dict:
    by_candidate = {row["destination_candidate_id"]: row for row in candidates}
    destination_groups: dict[str, list[dict]] = defaultdict(list)
    facet_groups: dict[str, list[dict]] = defaultdict(list)
    for segment in segments:
        if segment["destination_candidate_id"]:
            destination_groups[segment["destination_candidate_id"]].append(segment)
        for facet in segment["topic_facet_candidates"]:
            if facet != "general_or_unresolved":
                facet_groups[facet].append(segment)

    destination_nodes = []
    for destination_id, linked_segments in sorted(destination_groups.items()):
        candidate = by_candidate.get(destination_id, {})
        destination_nodes.append({
            "destination_candidate_id": destination_id,
            "label": candidate.get("label"),
            "confidence": candidate.get("confidence"),
            "link_status": "heuristic_candidate_unreviewed",
            "linked_topic_segment_ids": [item["topic_segment_id"] for item in linked_segments],
            "source_spans": [span for item in linked_segments for span in item["source_spans"]],
        })

    topic_nodes = []
    for facet, linked_segments in sorted(facet_groups.items()):
        topic_nodes.append({
            "topic_facet": facet,
            "link_status": "controlled_vocabulary_candidate_unreviewed",
            "linked_topic_segment_ids": [item["topic_segment_id"] for item in linked_segments],
            "linked_destination_candidate_ids": sorted({
                item["destination_candidate_id"] for item in linked_segments if item["destination_candidate_id"]
            }),
        })
    return {
        "description": "Cross-segment groups are proposed navigation links; they do not merge source text or prove topical equivalence.",
        "destination_candidate_nodes": destination_nodes,
        "topic_facet_nodes": topic_nodes,
    }


def preview(segments: list[dict], chunks_by_parent: dict[str, list[dict]], strategy: str) -> str:
    rows = [
        f"# Chunk preview: {strategy}",
        "",
        "HiChunk-inspired hierarchy: topic parent -> bounded source-grounded child chunks.",
        "Destination links use the optional alias file; topic facets are heuristic candidates for manual review.",
        "Distant passages are linked by IDs; their source text is not concatenated.",
        f"Topic parents: {len(segments)} | Leaf chunks: {sum(len(v) for v in chunks_by_parent.values())}",
        "",
    ]
    for segment in segments:
        rows.extend([
            f"## {segment['topic_segment_id']} — {segment['topic_label_candidate']}",
            f"Destination candidate: {segment['destination_label_candidate'] or 'unresolved'} | confidence: {segment['destination_confidence']}",
            f"Source units: {segment['unit_start']}-{segment['unit_end']} | words: {segment['word_count']}",
            f"Topic facets: {', '.join(segment['topic_facet_candidates'])}",
            f"Keywords: {', '.join(segment['topic_keyword_candidates']) or 'none'}",
            f"Boundary before: {', '.join(segment['boundary_before'])}",
            f"Child chunks: {', '.join(segment['child_chunk_ids']) or 'none'}",
            "",
        ])
        for chunk in chunks_by_parent.get(segment["topic_segment_id"], []):
            sources = ", ".join(
                f"{span['source_file']} L{span['line_start']}-L{span['line_end']}"
                for span in chunk["source_spans"]
            )
            rows.extend([
                f"### {chunk['chunk_id']} | {chunk['whitespace_word_count']} whitespace words",
                f"Source: {sources}",
                "",
                chunk["text"],
                "",
            ])
    return "\n".join(rows)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Create a hierarchical topic-aware chunking proposal for Hindi tourism documents.")
    parser.add_argument("--corpus", type=Path, default=base.DEFAULT_CORPUS)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--destination-aliases", type=Path, default=DEFAULT_ALIASES,
                        help="Optional reviewed JSON map: canonical destination -> list of name variants")
    parser.add_argument("--embedding-model", default=base.MODEL_ID)
    parser.add_argument("--boundary-percentile", type=float, default=18.0)
    parser.add_argument("--min-boundary-gap", type=int, default=4)
    parser.add_argument("--max-words", type=int, default=180)
    return parser


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace", line_buffering=True)
    args = build_parser().parse_args(argv)
    if not 0 < args.boundary_percentile < 100:
        raise ValueError("--boundary-percentile must be between 0 and 100")
    if args.min_boundary_gap < 1:
        raise ValueError("--min-boundary-gap must be at least 1")
    corpus_dir = args.corpus.resolve()
    output_root = args.output_dir.resolve()
    run_id = datetime.now().astimezone().strftime("%Y%m%d_%H%M%S")
    output_dir = output_root / STRATEGY / run_id
    started = time.perf_counter()

    base.log("=" * 78)
    base.log("HINDI TOURISM — HIERARCHICAL TOPIC CHUNKING (METHOD 7)")
    base.log(f"Run ID: {run_id}")
    base.log("Scope: chunk generation and manual inspection only | no retrieval or evaluation")
    base.log("Method: HiChunk-inspired topic parents, bounded child chunks, and candidate links")
    base.log("=" * 78)

    base.log("[1/6] Loading the 60 files as one numerically ordered source stream...")
    units, manifest = base.load_corpus(corpus_dir)
    base.log(f"      {len(manifest)} files | {len(units):,} non-empty source lines")
    base.log("      File boundaries do not force topic boundaries; original file/line provenance is retained.")

    base.log("[2/6] Loading the multilingual sentence model on CPU for Hindi semantic boundaries...")
    base.log(f"      Model: {args.embedding_model}")
    vectors, embedding_info = base.load_sentence_embeddings([unit.text for unit in units], args.embedding_model)
    base.log(f"      Encoded {len(vectors):,} lines | device: {embedding_info.get('device', 'unknown')}")

    base.log("[3/6] Detecting topic-parent boundaries from semantic valleys and title-like cues...")
    boundaries, boundary_reasons, boundary_info = detect_topic_boundaries(
        vectors, units, args.boundary_percentile, args.min_boundary_gap
    )
    base.log(f"      {len(boundaries):,} proposed parent boundaries")

    base.log("[4/6] Building topic parents and bounded source-contiguous child chunks...")
    aliases, alias_status = read_aliases(args.destination_aliases.resolve())
    if alias_status == "reviewed_alias_file":
        base.log(f"      Loaded reviewed destination aliases from {args.destination_aliases.resolve()}")
    else:
        base.log("      No destination alias file found; destination links will remain unresolved.")
    parents = make_topic_segments(units, boundaries, boundary_reasons, aliases)
    chunks = make_leaf_chunks(parents, units, args.max_words)
    chunks_by_parent: dict[str, list[dict]] = defaultdict(list)
    for chunk in chunks:
        chunks_by_parent[chunk["parent_topic_id"]].append(chunk)
    base.log(f"      {len(parents):,} topic parents | {len(chunks):,} leaf chunks")

    base.log("[5/6] Linking repeated destination candidates and topic facets across the corpus...")
    corpus_candidates = destination_candidates(units, aliases)
    links = make_cross_links(parents, corpus_candidates)
    base.log(f"      {len(links['destination_candidate_nodes']):,} destination candidate groups | {len(links['topic_facet_nodes']):,} topic facet groups")

    base.log("[6/6] Writing a separate, inspectable output directory...")
    output_dir.mkdir(parents=True, exist_ok=False)
    settings = {
        "method_description": "HiChunk-inspired hierarchy adapted for Hindi tourism; not a faithful HiChunk reproduction",
        "semantic_boundary_model": embedding_info,
        "boundary_parameters": boundary_info,
        "soft_max_whitespace_words_per_leaf_chunk": args.max_words,
        "oversized_single_line_policy": "keep intact and mark exceeds_soft_word_limit; never split within a source line",
        "destination_alias_file": str(args.destination_aliases.resolve()),
        "destination_alias_status": alias_status,
        "destination_labels": "only exact canonical aliases from the optional alias file; no automatic Hindi NER is claimed",
        "topic_labels": "controlled Hindi keyword facets and salient terms; unreviewed candidates",
        "source_stream": "all 60 files sorted by numeric mor-<start>-<end> range; file boundaries do not force topic boundaries",
        "retrieval_or_evaluation_run": False,
    }
    payload = {
        "schema_version": 1,
        "run_id": run_id,
        "strategy": STRATEGY,
        "settings": settings,
        "input_unit_count": len(units),
        "topic_parent_count": len(parents),
        "chunk_count": len(chunks),
        "source_files": manifest,
        "topic_parents": parents,
        "chunks": chunks,
    }
    (output_dir / "chunks.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (output_dir / "topic_tree.json").write_text(json.dumps({
        "schema_version": 1,
        "root": "corpus",
        "hierarchy": "corpus -> topic parent -> leaf chunk",
        "topic_parents": [{
            "topic_segment_id": item["topic_segment_id"],
            "unit_start": item["unit_start"],
            "unit_end": item["unit_end"],
            "source_spans": item["source_spans"],
            "topic_label_candidate": item["topic_label_candidate"],
            "topic_facet_candidates": item["topic_facet_candidates"],
            "destination_candidate_id": item["destination_candidate_id"],
            "child_chunk_ids": item["child_chunk_ids"],
        } for item in parents],
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (output_dir / "cross_links.json").write_text(json.dumps(links, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (output_dir / "chunk_preview.md").write_text(preview(parents, chunks_by_parent, STRATEGY), encoding="utf-8")

    sizes = [chunk["whitespace_word_count"] for chunk in chunks]
    summary = {
        "strategy": STRATEGY,
        "run_id": run_id,
        "output_dir": str(output_dir),
        "chunks_json": str(output_dir / "chunks.json"),
        "chunk_preview": str(output_dir / "chunk_preview.md"),
        "topic_tree_json": str(output_dir / "topic_tree.json"),
        "cross_links_json": str(output_dir / "cross_links.json"),
        "source_file_count": len(manifest),
        "input_line_count": len(units),
        "topic_parent_count": len(parents),
        "leaf_chunk_count": len(chunks),
        "destination_candidate_group_count": len(links["destination_candidate_nodes"]),
        "topic_facet_group_count": len(links["topic_facet_nodes"]),
        "mean_leaf_words": round(sum(sizes) / len(sizes), 2) if sizes else 0,
        "max_leaf_words": max(sizes, default=0),
        "oversoft_limit_chunks": sum(chunk["exceeds_soft_word_limit"] for chunk in chunks),
        "elapsed_seconds": round(time.perf_counter() - started, 3),
        "review_note": "Destination/topic labels and links are unreviewed candidates; inspect chunk_preview.md and chunks.json before using them.",
    }
    (output_dir / "strategy_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    base.log(f"      chunks.json       -> {output_dir / 'chunks.json'}")
    base.log(f"      chunk_preview.md  -> {output_dir / 'chunk_preview.md'}")
    base.log(f"      topic_tree.json   -> {output_dir / 'topic_tree.json'}")
    base.log(f"      cross_links.json  -> {output_dir / 'cross_links.json'}")
    base.log(f"      strategy_summary -> {output_dir / 'strategy_summary.json'}")
    base.log(f"Finished in {summary['elapsed_seconds']:.1f}s. Review the preview; labels are candidates, not verified annotations.")
    base.log("=" * 78)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        base.log(f"HIERARCHICAL CHUNKING FAILED: {type(exc).__name__}: {exc}")
        raise
