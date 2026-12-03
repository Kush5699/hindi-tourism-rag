"""Generate inspectable Hindi tourism chunks with one runner.

The 60 numbered source files are treated as one ordered stream. Every chunk
keeps one or more physical source-file/line spans so windows may cross file
boundaries without losing provenance.

This script only creates chunking outputs. It does not read the evaluation
queries, build a retrieval index, or run retrieval.
"""

from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from datetime import datetime
import csv
import hashlib
import json
import math
import re
import statistics
import sys
import time
import unicodedata
from pathlib import Path
from typing import Iterable


ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CORPUS = ROOT / "data" / "corpus" / "tourism_hindi"
DEFAULT_OUTPUT = ROOT / "results" / "chunking"
MODEL_ID = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

SOURCE_RE = re.compile(r"mor-(\d+)-(\d+)-posn-name\.txt$", re.IGNORECASE)
LEXICAL_RE = re.compile(r"[\u0900-\u097F]+|[A-Za-z]+|[0-9]+")
WHITESPACE_RE = re.compile(r"\S+")

STOPWORDS = {
    "अधिक", "अथवा", "अपनी", "अपने", "अब", "अगर", "और", "इस", "इसके", "इसमें", "इसी",
    "इतना", "एक", "एवं", "कई", "का", "कि", "किया", "की", "के", "को", "कुछ", "जहाँ",
    "जहां", "जब", "जो", "तथा", "द्वारा", "नहीं", "पर", "पहले", "भी", "में", "यह", "यहाँ",
    "यहां", "या", "रहा", "रही", "रहे", "लिए", "वह", "वे", "सकते", "साथ", "से", "है", "हैं",
    "था", "थे", "थी", "हो", "हुआ", "हुई", "होता", "होती", "होते", "कर", "करने", "क्योंकि",
    "तक", "तो", "न", "अपने", "हम", "हमारे", "उन", "उनके", "जिस", "जिसे", "वाले", "वाली",
    "वाला", "वहाँ", "वहां", "ही", "दिया", "जाता", "जाती", "जाते", "रूप", "एक", "लिए",
    "the", "and", "or", "of", "to", "in", "for", "on", "at", "by", "with", "from", "is",
    "are", "was", "were", "be", "as", "an", "a", "it", "its", "this", "that", "these",
}


@dataclass(frozen=True)
class Unit:
    """A non-empty physical source line in the concatenated corpus stream."""

    index: int
    source_file: str
    line_number: int
    text: str


@dataclass(frozen=True)
class WordUnit:
    index: int
    source_file: str
    line_number: int
    char_start: int
    char_end: int
    text: str


def log(message: str) -> None:
    print(message, flush=True)


def source_sort_key(path: Path) -> tuple[int, int, str]:
    match = SOURCE_RE.match(path.name)
    if not match:
        return (10**12, 10**12, path.name.casefold())
    return (int(match.group(1)), int(match.group(2)), path.name.casefold())


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def load_corpus(corpus_dir: Path) -> tuple[list[Unit], list[dict]]:
    files = sorted(corpus_dir.glob("mor-*-*-posn-name.txt"), key=source_sort_key)
    if len(files) != 60:
        raise ValueError(f"Expected 60 source files, found {len(files)} in {corpus_dir}")

    units: list[Unit] = []
    manifest_files: list[dict] = []
    next_index = 0
    for path in files:
        raw_lines = path.read_text(encoding="utf-8-sig").splitlines()
        nonempty = 0
        for physical_line, raw in enumerate(raw_lines, start=1):
            text = raw.strip()
            if not text:
                continue
            next_index += 1
            nonempty += 1
            units.append(Unit(next_index, path.name, physical_line, text))
        manifest_files.append({
            "source_file": path.name,
            "sha256": sha256_file(path),
            "physical_line_count": len(raw_lines),
            "nonempty_line_count": nonempty,
        })

    if not units:
        raise ValueError(f"No non-empty source lines found in {corpus_dir}")
    return units, manifest_files


def whitespace_word_units(units: list[Unit]) -> list[WordUnit]:
    words: list[WordUnit] = []
    for unit in units:
        for match in WHITESPACE_RE.finditer(unit.text):
            words.append(WordUnit(
                index=len(words) + 1,
                source_file=unit.source_file,
                line_number=unit.line_number,
                char_start=match.start(),
                char_end=match.end(),
                text=match.group(0),
            ))
    return words


def lexical_tokens(text: str) -> list[str]:
    normalized = unicodedata.normalize("NFC", text).casefold()
    return [
        token for token in LEXICAL_RE.findall(normalized)
        if len(token) > 1 and token not in STOPWORDS
    ]


def source_spans(origins: Iterable[tuple[str, int, int, int]]) -> list[dict]:
    """Collapse unit origins into auditable file/line/character ranges."""
    result: list[dict] = []
    for source_file, line_number, char_start, char_end in origins:
        if result and result[-1]["source_file"] == source_file:
            previous = result[-1]
            if previous["line_start"] <= line_number <= previous["line_end"]:
                # Word windows may contribute several words from the same line.
                if previous["line_start"] == previous["line_end"]:
                    previous["char_start"] = min(previous["char_start"], char_start)
                    previous["char_end"] = max(previous["char_end"], char_end)
                continue
            if previous["line_end"] + 1 == line_number:
                # A multi-line span has meaningful line bounds but no single
                # character range, so clear the line-local character offsets.
                previous["line_end"] = line_number
                previous["char_start"] = None
                previous["char_end"] = None
                continue
        result.append({
            "source_file": source_file,
            "line_start": line_number,
            "line_end": line_number,
            "char_start": char_start,
            "char_end": char_end,
        })
    return result


def spans_for_lines(units: list[Unit]) -> list[dict]:
    return source_spans((u.source_file, u.line_number, 0, len(u.text)) for u in units)


def spans_for_words(words: list[WordUnit]) -> list[dict]:
    return source_spans(
        (u.source_file, u.line_number, u.char_start, u.char_end) for u in words
    )


def render_lines(units: list[Unit]) -> str:
    return "\n".join(unit.text for unit in units)


def render_words(words: list[WordUnit]) -> str:
    rendered: list[str] = []
    current_key: tuple[str, int] | None = None
    for word in words:
        key = (word.source_file, word.line_number)
        if current_key is None:
            rendered.append(word.text)
        elif key == current_key:
            rendered.append(" " + word.text)
        else:
            rendered.append("\n" + word.text)
        current_key = key
    return "".join(rendered)


def topic_keyword_candidates(text: str, limit: int = 6) -> list[str]:
    counts = Counter(lexical_tokens(text))
    return [word for word, _ in counts.most_common(limit)]


def make_chunk(
    *,
    strategy: str,
    number: int,
    text: str,
    spans: list[dict],
    unit_start: int,
    unit_end: int,
    overlap_units: int = 0,
    topic_segment_index: int | None = None,
    topic_boundary_before: str | None = None,
    topic_keywords: list[str] | None = None,
    exceeds_soft_limit: bool = False,
) -> dict:
    return {
        "chunk_id": f"{strategy}:{number:05d}",
        "chunking_strategy": strategy,
        "unit_start": unit_start,
        "unit_end": unit_end,
        "source_spans": spans,
        "source_files": list(dict.fromkeys(span["source_file"] for span in spans)),
        "crosses_source_file_boundary": len({span["source_file"] for span in spans}) > 1,
        "overlap_units_from_previous": overlap_units,
        "topic_segment_index": topic_segment_index,
        "topic_boundary_before": topic_boundary_before,
        "topic_keywords_candidates": topic_keywords or [],
        "whitespace_word_count": len(text.split()),
        "character_count": len(text),
        "exceeds_soft_word_limit": exceeds_soft_limit,
        "text": text,
    }


def fixed_line_chunks(units: list[Unit], window: int, overlap: int, strategy: str) -> list[dict]:
    if window < 1 or overlap < 0 or overlap >= window:
        raise ValueError("Line window must be positive and overlap must be smaller than window")
    stride = window - overlap
    chunks: list[dict] = []
    start = 0
    while start < len(units):
        batch = units[start:start + window]
        if not batch:
            break
        chunks.append(make_chunk(
            strategy=strategy,
            number=len(chunks) + 1,
            text=render_lines(batch),
            spans=spans_for_lines(batch),
            unit_start=batch[0].index,
            unit_end=batch[-1].index,
            overlap_units=overlap if start > 0 else 0,
        ))
        if start + window >= len(units):
            break
        start += stride
    return chunks


def fixed_word_chunks(words: list[WordUnit], window: int, overlap: int, strategy: str) -> list[dict]:
    if window < 1 or overlap < 0 or overlap >= window:
        raise ValueError("Word window must be positive and overlap must be smaller than window")
    stride = window - overlap
    chunks: list[dict] = []
    start = 0
    while start < len(words):
        batch = words[start:start + window]
        if not batch:
            break
        chunks.append(make_chunk(
            strategy=strategy,
            number=len(chunks) + 1,
            text=render_words(batch),
            spans=spans_for_words(batch),
            unit_start=batch[0].index,
            unit_end=batch[-1].index,
            overlap_units=overlap if start > 0 else 0,
        ))
        if start + window >= len(words):
            break
        start += stride
    return chunks


def cosine_dense(left, right) -> float:
    import numpy as np

    left = np.asarray(left).reshape(-1)
    right = np.asarray(right).reshape(-1)
    denom = float(np.linalg.norm(left) * np.linalg.norm(right))
    if denom == 0.0:
        return 0.0
    return float(np.dot(left, right) / denom)


def lexical_matrix(units: list[Unit]):
    from sklearn.feature_extraction.text import TfidfVectorizer

    def tokenize(text: str) -> list[str]:
        return lexical_tokens(text)

    vectorizer = TfidfVectorizer(
        tokenizer=tokenize,
        token_pattern=None,
        lowercase=False,
        norm="l2",
        sublinear_tf=True,
        dtype="float32",
    )
    matrix = vectorizer.fit_transform([unit.text for unit in units])
    return matrix


def sparse_cosine(left, right) -> float:
    import numpy as np

    left_vec = np.asarray(left).reshape(-1)
    right_vec = np.asarray(right).reshape(-1)
    denom = float(np.linalg.norm(left_vec) * np.linalg.norm(right_vec))
    if denom == 0.0:
        return 0.0
    return float(np.dot(left_vec, right_vec) / denom)


def local_cohesion_profile(matrix, window: int) -> list[float]:
    n = matrix.shape[0]
    profile = [0.0] * (n + 1)
    for boundary in range(1, n):
        left_start = max(0, boundary - window)
        right_end = min(n, boundary + window)
        left = matrix[left_start:boundary].mean(axis=0)
        right = matrix[boundary:right_end].mean(axis=0)
        profile[boundary] = sparse_cosine(left, right)
    return profile


def local_peak_boundaries(
    scores: list[float],
    percentile: float,
    min_gap: int,
    *,
    larger_is_boundary: bool = True,
) -> list[int]:
    import numpy as np

    if len(scores) < 4:
        return []
    interior = np.asarray(scores[1:-1], dtype=np.float32)
    if interior.size == 0:
        return []
    threshold = float(np.percentile(interior, percentile))
    candidates: list[tuple[float, int]] = []
    for boundary in range(2, len(scores) - 1):
        value = scores[boundary]
        before = scores[boundary - 1]
        after = scores[boundary + 1]
        peak = value >= before and value >= after if larger_is_boundary else value <= before and value <= after
        passes = value >= threshold if larger_is_boundary else value <= threshold
        if peak and passes:
            candidates.append((value, boundary))
    candidates.sort(key=lambda item: ((-item[0]) if larger_is_boundary else item[0], item[1]))
    selected: list[int] = []
    for _, boundary in candidates:
        if all(abs(boundary - chosen) >= min_gap for chosen in selected):
            selected.append(boundary)
    return sorted(selected)


def texttiling_boundaries(matrix, window: int = 3) -> tuple[list[int], dict]:
    import numpy as np

    profile = local_cohesion_profile(matrix, window)
    depths = [0.0] * len(profile)
    radius = max(2, window * 2)
    for boundary in range(2, len(profile) - 1):
        valley = profile[boundary]
        left_peak = max(profile[max(1, boundary - radius):boundary], default=valley)
        right_peak = max(profile[boundary + 1:min(len(profile) - 1, boundary + radius + 1)], default=valley)
        depths[boundary] = max(0.0, left_peak - valley) + max(0.0, right_peak - valley)

    depth_values = np.asarray(depths[2:-2], dtype=np.float32)
    if depth_values.size == 0 or float(depth_values.max(initial=0.0)) == 0.0:
        return [], {"profile": "lexical-cohesion valley depth", "threshold": None, "window_lines": window}
    threshold = float(np.mean(depth_values) + 0.15 * np.std(depth_values))
    scaled = [0.0 if i < 2 or i >= len(depths) - 2 else depths[i] for i in range(len(depths))]
    # Keep only local depth peaks above an adaptive threshold.
    candidates = []
    for boundary in range(2, len(scaled) - 2):
        if (scaled[boundary] >= threshold
                and scaled[boundary] >= scaled[boundary - 1]
                and scaled[boundary] >= scaled[boundary + 1]):
            candidates.append((scaled[boundary], boundary))
    candidates.sort(key=lambda item: (-item[0], item[1]))
    selected: list[int] = []
    for _, boundary in candidates:
        if all(abs(boundary - chosen) >= window for chosen in selected):
            selected.append(boundary)
    return sorted(selected), {
        "profile": "TextTiling-style lexical cohesion and depth scores",
        "threshold": threshold,
        "window_lines": window,
        "implementation_note": "TextTiling-style implementation adapted to the corpus line units; parameters are explicit for inspection.",
    }


def c99_style_boundaries(matrix, percentile: float = 88.0, rank_radius: int = 5) -> tuple[list[int], dict]:
    """C99-style local rank transform plus within/cross-block contrast.

    The original C99 includes its own divisive clustering stop rule. This
    implementation keeps the characteristic local similarity rank transform
    and uses a transparent percentile threshold for human inspection.
    """
    import numpy as np

    similarity = (matrix @ matrix.T).toarray().astype(np.float32, copy=False)
    n = similarity.shape[0]
    rank_sum = np.zeros((n, n), dtype=np.uint8)
    rank_count = np.zeros((n, n), dtype=np.uint8)
    radius = max(1, int(rank_radius))
    for row_offset in range(-radius, radius + 1):
        for col_offset in range(-radius, radius + 1):
            if row_offset == 0 and col_offset == 0:
                continue
            row_start = max(0, -row_offset)
            row_end = min(n, n - row_offset)
            col_start = max(0, -col_offset)
            col_end = min(n, n - col_offset)
            center = similarity[row_start:row_end, col_start:col_end]
            neighbor = similarity[row_start + row_offset:row_end + row_offset,
                                  col_start + col_offset:col_end + col_offset]
            rank_sum[row_start:row_end, col_start:col_end] += (center > neighbor)
            rank_count[row_start:row_end, col_start:col_end] += 1
    ranked = rank_sum.astype(np.float32) / np.maximum(rank_count, 1)

    scores = [0.0] * (n + 1)
    context = max(3, rank_radius)
    for boundary in range(2, n - 1):
        left_start = max(0, boundary - context)
        right_end = min(n, boundary + context)
        left_in = ranked[left_start:boundary, left_start:boundary]
        right_in = ranked[boundary:right_end, boundary:right_end]
        cross = ranked[left_start:boundary, boundary:right_end]
        within = (float(left_in.mean()) + float(right_in.mean())) / 2 if left_in.size and right_in.size else 0.0
        across = float(cross.mean()) if cross.size else 0.0
        scores[boundary] = within - across

    boundaries = local_peak_boundaries(scores, percentile, max(3, context // 2), larger_is_boundary=True)
    return boundaries, {
        "profile": "C99-style local rank matrix and within-vs-cross-block contrast",
        "rank_radius": rank_radius,
        "boundary_percentile": percentile,
        "implementation_note": "C99-inspired variant, not an exact reproduction of C99's original divisive-clustering stop rule.",
    }


def load_sentence_embeddings(texts: list[str], model_id: str) -> tuple[object, dict]:
    try:
        import torch
        from huggingface_hub import snapshot_download
        from sentence_transformers import SentenceTransformer
    except ImportError as exc:
        raise RuntimeError(
            "Semantic strategies need sentence-transformers and huggingface-hub. "
            "Install them with: python -m pip install sentence-transformers huggingface-hub"
        ) from exc

    # This machine's installed PyTorch does not support its RTX 5050 (sm_120),
    # so keep this chunking-only model run on CPU and cap thread oversubscription.
    torch.set_num_threads(min(4, max(1, torch.get_num_threads())))
    model_path = snapshot_download(repo_id=model_id, local_files_only=True)
    model = SentenceTransformer(model_path, device="cpu")
    vectors = model.encode(
        texts,
        batch_size=48,
        show_progress_bar=False,
        normalize_embeddings=True,
        convert_to_numpy=True,
    )
    return vectors, {
        "model_id": model_id,
        "model_snapshot": Path(model_path).name,
        "device": "cpu",
        "normalized_embeddings": True,
        "sentence_count": len(texts),
    }


def semantic_breakpoint_boundaries(vectors, percentile: float = 20.0) -> tuple[list[int], dict]:
    import numpy as np

    adjacent = np.sum(vectors[:-1] * vectors[1:], axis=1)
    scores = [0.0] + [float(value) for value in adjacent] + [0.0]
    # The boundary score is low adjacent sentence similarity.
    boundaries = local_peak_boundaries(scores, percentile, min_gap=3, larger_is_boundary=False)
    return boundaries, {
        "profile": "adjacent multilingual sentence-embedding cosine similarity",
        "boundary_similarity_percentile": percentile,
        "minimum_gap_units": 3,
    }


def extractive_summary_boundaries(
    vectors,
    context_lines: int = 48,
    context_overlap: int = 12,
    summary_sentences: int = 3,
    percentile: float = 82.0,
) -> tuple[list[int], dict]:
    """PIC-inspired proxy using extractive local pseudo-summaries.

    PIC uses generated summaries as pseudo-instructions. Here, representative
    source sentences are selected with embedding-based MMR to avoid requiring
    an external generative model. The output labels itself as a proxy.
    """
    import numpy as np

    n = len(vectors)
    stride = max(1, context_lines - context_overlap)
    boundary_votes = np.zeros(n + 1, dtype=np.float32)
    boundary_support = np.zeros(n + 1, dtype=np.float32)
    contexts = 0
    for start in range(0, n, stride):
        end = min(n, start + context_lines)
        block = vectors[start:end]
        if len(block) < 4:
            continue
        centroid = block.mean(axis=0)
        norm = float(np.linalg.norm(centroid))
        if norm:
            centroid = centroid / norm
        relevance = block @ centroid
        selected: list[int] = [int(np.argmax(relevance))]
        while len(selected) < min(summary_sentences, len(block)):
            max_selected_similarity = np.max(block @ block[selected].T, axis=1)
            mmr = 0.70 * relevance - 0.30 * max_selected_similarity
            mmr[selected] = -np.inf
            selected.append(int(np.argmax(mmr)))
        pseudo_summary = block[selected].mean(axis=0)
        summary_norm = float(np.linalg.norm(pseudo_summary))
        if summary_norm:
            pseudo_summary = pseudo_summary / summary_norm
        affinity = block @ pseudo_summary
        local_scores = np.zeros(len(block) + 1, dtype=np.float32)
        for offset in range(1, len(block)):
            semantic_change = 1.0 - float(np.dot(block[offset - 1], block[offset]))
            summary_change = abs(float(affinity[offset]) - float(affinity[offset - 1]))
            local_scores[offset] = 0.65 * semantic_change + 0.35 * summary_change
        boundary_votes[start:end + 1] += local_scores
        boundary_support[start:end + 1] += (local_scores > 0).astype(np.float32)
        contexts += 1
        if end == n:
            break

    scores = np.divide(
        boundary_votes,
        np.maximum(boundary_support, 1.0),
        out=np.zeros_like(boundary_votes),
        where=boundary_support > 0,
    )
    boundaries = local_peak_boundaries(scores.tolist(), percentile, min_gap=3, larger_is_boundary=True)
    return boundaries, {
        "profile": "PIC-inspired extractive local pseudo-summary affinity + adjacent semantic change",
        "context_lines": context_lines,
        "context_overlap_lines": context_overlap,
        "summary_sentences_per_context": summary_sentences,
        "boundary_percentile": percentile,
        "contexts_processed": contexts,
        "implementation_note": "Extractive approximation for inspection; the PIC paper uses generated document summaries, so this is not a faithful PIC reproduction.",
    }


def split_segments_by_soft_size(
    units: list[Unit],
    boundaries: list[int],
    strategy: str,
    max_words: int,
) -> list[dict]:
    if max_words < 1:
        raise ValueError("max_words must be positive")
    starts = [0, *sorted(set(boundaries))]
    ends = [*sorted(set(boundaries)), len(units)]
    chunks: list[dict] = []
    segment_index = 0
    for segment_start, segment_end in zip(starts, ends):
        if segment_start >= segment_end:
            continue
        segment_index += 1
        segment_units = units[segment_start:segment_end]
        segment_keyword_text = render_lines(segment_units)
        keywords = topic_keyword_candidates(segment_keyword_text)
        current: list[Unit] = []
        current_words = 0
        local_chunks: list[tuple[list[Unit], bool]] = []
        for unit in segment_units:
            word_count = len(unit.text.split())
            if current and current_words + word_count > max_words:
                local_chunks.append((current, False))
                current, current_words = [], 0
            current.append(unit)
            current_words += word_count
            if current_words > max_words:
                local_chunks.append((current, True))
                current, current_words = [], 0
        if current:
            local_chunks.append((current, False))

        for part_index, (part, too_large) in enumerate(local_chunks):
            start_idx = part[0].index - 1
            end_idx = part[-1].index
            reason = "stream_start" if segment_start == 0 else "algorithm_boundary"
            if part_index > 0:
                reason = "soft_size_limit_within_topic_segment"
            chunks.append(make_chunk(
                strategy=strategy,
                number=len(chunks) + 1,
                text=render_lines(part),
                spans=spans_for_lines(part),
                unit_start=start_idx + 1,
                unit_end=end_idx,
                topic_segment_index=segment_index,
                topic_boundary_before=reason,
                topic_keywords=keywords,
                exceeds_soft_limit=too_large,
            ))
    return chunks


def build_preview(chunks: list[dict], strategy: str) -> str:
    rows = [
        f"# Chunk preview: {strategy}",
        "",
        f"Chunk count: {len(chunks)}",
        "Source positions refer to the original files; windows may cross file boundaries.",
        "",
    ]
    for chunk in chunks:
        spans = ", ".join(
            f"{span['source_file']} L{span['line_start']}-L{span['line_end']}"
            for span in chunk["source_spans"]
        )
        rows.extend([
            f"## {chunk['chunk_id']}",
            f"Source: {spans}",
            f"Words: {chunk['whitespace_word_count']} | Overlap units: {chunk['overlap_units_from_previous']}",
        ])
        if chunk.get("topic_segment_index") is not None:
            rows.append(
                f"Topic segment: {chunk['topic_segment_index']} | Boundary: {chunk['topic_boundary_before']}"
            )
            rows.append("Topic keyword candidates: " + (", ".join(chunk["topic_keywords_candidates"]) or "none"))
        rows.extend(["", chunk["text"], ""])
    return "\n".join(rows)


def write_strategy_output(
    output_root: Path,
    run_id: str,
    strategy: str,
    chunks: list[dict],
    corpus_manifest: list[dict],
    settings: dict,
    input_unit_count: int,
    boundary_count: int | None = None,
) -> tuple[Path, dict]:
    strategy_dir = output_root / strategy / run_id
    strategy_dir.mkdir(parents=True, exist_ok=False)
    chunks_path = strategy_dir / "chunks.json"
    payload = {
        "schema_version": 1,
        "run_id": run_id,
        "strategy": strategy,
        "input_unit_count": input_unit_count,
        "chunk_count": len(chunks),
        "boundary_count": boundary_count,
        "source_files_are_one_ordered_stream": True,
        "chunk_size_measure": "whitespace-separated units for the control window; whitespace word count is also recorded for all chunks",
        "settings": settings,
        "source_files": corpus_manifest,
        "chunks": chunks,
    }
    chunks_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (strategy_dir / "chunk_preview.md").write_text(build_preview(chunks, strategy), encoding="utf-8")

    sizes = [chunk["whitespace_word_count"] for chunk in chunks]
    summary = {
        "strategy": strategy,
        "output_dir": str(strategy_dir),
        "chunks_json": str(chunks_path),
        "chunk_count": len(chunks),
        "boundary_count": boundary_count,
        "cross_file_chunk_count": sum(chunk["crosses_source_file_boundary"] for chunk in chunks),
        "mean_whitespace_words": round(statistics.mean(sizes), 2) if sizes else 0.0,
        "median_whitespace_words": round(statistics.median(sizes), 2) if sizes else 0.0,
        "max_whitespace_words": max(sizes, default=0),
        "over_soft_limit_count": sum(chunk["exceeds_soft_word_limit"] for chunk in chunks),
        "settings": settings,
    }
    (strategy_dir / "strategy_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return strategy_dir, summary


def write_comparison(run_id: str, output_root: Path, summaries: list[dict], global_info: dict) -> Path:
    compare_dir = output_root / "_comparisons" / run_id
    compare_dir.mkdir(parents=True, exist_ok=False)
    csv_path = compare_dir / "chunking_comparison.csv"
    fields = [
        "strategy", "chunk_count", "boundary_count", "cross_file_chunk_count",
        "mean_whitespace_words", "median_whitespace_words", "max_whitespace_words",
        "over_soft_limit_count", "chunks_json",
    ]
    with csv_path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(summaries)
    global_info["strategy_summaries"] = summaries
    global_info["comparison_csv"] = str(csv_path)
    (compare_dir / "run_summary.json").write_text(
        json.dumps(global_info, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return csv_path


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Create overlapping and topic-aware chunks for the Hindi tourism corpus."
    )
    parser.add_argument("--corpus", type=Path, default=DEFAULT_CORPUS)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--line-window", type=int, default=4)
    parser.add_argument("--line-overlap", type=int, default=1)
    parser.add_argument("--word-window", type=int, default=120)
    parser.add_argument("--word-overlap", type=int, default=24)
    parser.add_argument("--topic-max-words", type=int, default=180)
    parser.add_argument("--texttiling-window-lines", type=int, default=3)
    parser.add_argument("--c99-percentile", type=float, default=88.0)
    parser.add_argument("--semantic-percentile", type=float, default=20.0)
    parser.add_argument("--summary-percentile", type=float, default=82.0)
    parser.add_argument("--embedding-model", default=MODEL_ID)
    return parser


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace", line_buffering=True)
    args = build_parser().parse_args(argv)
    corpus_dir = args.corpus.resolve()
    output_root = args.output_dir.resolve()
    run_id = datetime.now().astimezone().strftime("%Y%m%d_%H%M%S")
    started = time.perf_counter()

    log("=" * 78)
    log("HINDI TOURISM CORPUS - CHUNKING STRATEGY RUNNER")
    log(f"Run ID: {run_id}")
    log("Retrieval: not run | Evaluation answers: not read")
    log("=" * 78)

    log("[1/7] Loading the 60 source files in numeric order...")
    units, file_manifest = load_corpus(corpus_dir)
    word_units = whitespace_word_units(units)
    unique_files = list(dict.fromkeys(unit.source_file for unit in units))
    log(
        f"      {len(unique_files)} files | {len(units):,} non-empty line units | "
        f"{len(word_units):,} whitespace word units"
    )
    log("      The files are one ordered stream; windows and segmenters can cross file boundaries.")

    summaries: list[dict] = []
    methods: list[tuple[str, callable, dict, int | None]] = []

    log("[2/7] Building overlapping line-window chunks...")
    line_strategy = f"overlap_line_w{args.line_window}_o{args.line_overlap}"
    line_chunks = fixed_line_chunks(units, args.line_window, args.line_overlap, line_strategy)
    methods.append((line_strategy, line_chunks, {
        "window_nonempty_lines": args.line_window,
        "overlap_lines": args.line_overlap,
        "streaming": "single ordered stream across all 60 files",
    }, None))
    log(f"      {len(line_chunks):,} chunks")

    log("[3/7] Building overlapping whitespace-word chunks...")
    word_strategy = f"overlap_word_w{args.word_window}_o{args.word_overlap}"
    word_chunks = fixed_word_chunks(word_units, args.word_window, args.word_overlap, word_strategy)
    methods.append((word_strategy, word_chunks, {
        "window_whitespace_units": args.word_window,
        "overlap_whitespace_units": args.word_overlap,
        "streaming": "single ordered stream across all 60 files",
    }, None))
    log(f"      {len(word_chunks):,} chunks")

    log("[4/7] Preparing Hindi lexical representations for TextTiling and C99-style segmentation...")
    try:
        lexical = lexical_matrix(units)
    except ValueError:
        log("      Lexical vocabulary is empty; skipping TextTiling and C99-style methods.")
        lexical = None

    topic_methods: list[tuple[str, list[int], dict]] = []
    if lexical is not None:
        log("      Running TextTiling-style lexical cohesion segmentation...")
        boundaries, settings = texttiling_boundaries(lexical, args.texttiling_window_lines)
        topic_methods.append(("topic_texttiling_style", boundaries, settings))
        log(f"      Proposed {len(boundaries):,} topic boundaries")

        log("      Running C99-style local-rank segmentation...")
        boundaries, settings = c99_style_boundaries(lexical, args.c99_percentile)
        topic_methods.append(("topic_c99_style", boundaries, settings))
        log(f"      Proposed {len(boundaries):,} topic boundaries")
    else:
        log("      TextTiling and C99-style outputs will be empty because no lexical features were available.")

    log("[5/7] Loading the multilingual sentence model on CPU and encoding Hindi lines...")
    log(f"      Model: {args.embedding_model}")
    try:
        vectors, embedding_info = load_sentence_embeddings([unit.text for unit in units], args.embedding_model)
    except Exception as exc:
        log(f"      Embedding-based strategies unavailable: {type(exc).__name__}: {exc}")
        log("      Continuing with overlapping, TextTiling-style, and C99-style outputs.")
        vectors = None
        embedding_info = {"model_id": args.embedding_model, "status": "unavailable", "error": str(exc)}

    if vectors is not None:
        log(f"      Encoded {len(vectors):,} lines with vector dimension {vectors.shape[1]}")

        log("      Running multilingual semantic-breakpoint segmentation...")
        boundaries, settings = semantic_breakpoint_boundaries(vectors, args.semantic_percentile)
        settings.update(embedding_info)
        topic_methods.append(("topic_semantic_breakpoint", boundaries, settings))
        log(f"      Proposed {len(boundaries):,} topic boundaries")

        log("      Running extractive summary-guided segmentation (PIC-inspired proxy)...")
        boundaries, settings = extractive_summary_boundaries(
            vectors,
            percentile=args.summary_percentile,
        )
        settings.update(embedding_info)
        topic_methods.append(("topic_summary_guided_proxy", boundaries, settings))
        log(f"      Proposed {len(boundaries):,} topic boundaries")
    else:
        log("      Semantic and summary-guided outputs will be skipped; lexical and fixed outputs remain available.")

    log("[6/7] Writing each strategy to its own directory with full chunk text...")
    output_root.mkdir(parents=True, exist_ok=True)
    for strategy, chunks, settings, boundary_count in methods:
        directory, summary = write_strategy_output(
            output_root, run_id, strategy, chunks, file_manifest, settings, len(units), boundary_count
        )
        summaries.append(summary)
        log(f"      {strategy}: {len(chunks):,} chunks -> {directory}")

    for strategy, boundaries, settings in topic_methods:
        chunks = split_segments_by_soft_size(units, boundaries, strategy, args.topic_max_words)
        settings["soft_max_whitespace_words_per_chunk"] = args.topic_max_words
        settings["size_split_policy"] = "split only inside a detected segment, at a physical line boundary; no overlap"
        directory, summary = write_strategy_output(
            output_root, run_id, strategy, chunks, file_manifest, settings, len(units), len(boundaries)
        )
        summaries.append(summary)
        log(f"      {strategy}: {len(boundaries):,} boundaries | {len(chunks):,} chunks -> {directory}")

    global_info = {
        "run_id": run_id,
        "purpose": "manual inspection of chunking strategies before retrieval experiments",
        "corpus_path": str(corpus_dir),
        "source_file_count": len(file_manifest),
        "nonempty_line_unit_count": len(units),
        "whitespace_word_unit_count": len(word_units),
        "stream_order": "source files sorted by numeric mor-<start>-<end> range; all files concatenated in that order",
        "provenance_policy": "every chunk stores one or more original filename/physical-line/character spans",
        "topic_label_policy": "topic methods produce unreviewed keyword candidates, not verified human topic labels",
        "no_retrieval": True,
        "embedding_model": embedding_info,
        "pic_note": "topic_summary_guided_proxy uses extractive local pseudo-summaries; it is PIC-inspired, not a faithful reproduction of the paper's generated-summary method",
        "elapsed_seconds": round(time.perf_counter() - started, 3),
    }
    comparison_path = write_comparison(run_id, output_root, summaries, global_info)
    log("[7/7] Chunking run complete.")
    log(f"      Comparison table: {comparison_path}")
    log(f"      Strategy output root: {output_root}")
    log("      Open each strategy's chunks.json or chunk_preview.md to inspect its chunks.")
    log("=" * 78)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        log(f"CHUNKING RUN FAILED: {type(exc).__name__}: {exc}")
        raise
