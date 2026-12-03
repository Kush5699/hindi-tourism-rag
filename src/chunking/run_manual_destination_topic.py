"""Build the source-grounded tourism graph from the manually marked boundaries."""

from collections import Counter
from datetime import datetime
import hashlib
import json
import re

import run_chunking as base


METHOD = "manual_destination_topic"
ANNOTATIONS = base.ROOT / "data" / "corpus" / "manual_destination_topics.txt"


def load_boundaries(files, line_count):
    manifest = "".join(f"{f['source_file']} {f['sha256']}\n" for f in files)
    digest = hashlib.sha256(manifest.encode()).hexdigest()
    header, *rows = ANNOTATIONS.read_text(encoding="utf-8-sig").splitlines()
    if header != f"# corpus_sha256 {digest}":
        raise ValueError("The corpus differs from the version used for manual annotation.")
    boundaries = []
    for number, row in enumerate(rows, 2):
        if not row.strip() or row.startswith("#"):
            continue
        match = re.fullmatch(r"(\d+) ([^|]+)\|([^|]+)(?:\|(.+))?", row)
        if not match:
            raise ValueError(f"Invalid annotation on row {number}")
        start, place, topic, note = match.groups()
        start = int(start)
        if not 1 <= start <= line_count or (boundaries and start <= boundaries[-1][0]):
            raise ValueError(f"Boundary out of order or outside corpus on row {number}")
        boundaries.append((start, place, topic, note))
    if not boundaries or boundaries[0][0] != 1:
        raise ValueError("The first passage must start at source unit 1.")
    return boundaries


def main():
    print("[1/4] Checking source files against the manual boundary map.", flush=True)
    units, files = base.load_corpus(base.DEFAULT_CORPUS)
    boundaries = load_boundaries(files, len(units))
    print(f"[2/4] Mapping {len(boundaries)} source passages across {len(files)} files.", flush=True)
    chunks, preview, nodes, edges = [], ["# Manual destination and topic passages", ""], {}, set()
    def node(kind, key, label):
        identifier = f"{kind}:{key}"
        nodes[identifier] = dict(id=identifier, type=kind, label=label)
        return identifier

    ends = [mark[0]-1 for mark in boundaries[1:]] + [len(units)]
    for number, ((start, place, topic, note), end) in enumerate(zip(boundaries, ends, strict=True), 1):
        group = units[start-1:end]
        reason = "stream_start" if not chunks else "topic_change" if chunks[-1]["destination"] == place else "destination_change"
        chunk = base.make_chunk(strategy=METHOD, number=number, text=base.render_lines(group),
                                spans=base.spans_for_lines(group), unit_start=start, unit_end=end,
                                topic_segment_index=number, topic_boundary_before=reason)
        chunk.update(destination=place, topic=topic, review_note=note, label_status="assistant_curated")
        chunks.append(chunk)
        # Parent paths are editorial groupings in the source, not geographic containment claims.
        parts = place.split(" / ")
        parent = node("destination", parts[0], parts[0])
        if len(parts) > 1:
            site = node("destination", place, parts[-1])
            edges.add((parent, "groups_site", site))
            parent = site
        topic_id = node("topic", topic, topic)
        passage_id = node("passage", chunk["chunk_id"], chunk["chunk_id"])
        edges.update([(parent, "has_passage", passage_id), (passage_id, "covers_topic", topic_id)])
        spans = ", ".join(f"{s['source_file']} L{s['line_start']}–{s['line_end']}" for s in chunk["source_spans"])
        preview.extend([f"## {number}. {place} — {topic}", "", spans, ""])
        if note:
            preview.extend([f"Review note — {note}", ""])
        preview.extend([chunk["text"], ""])
    print("[3/4] Verifying ordered source coverage and graph endpoints.", flush=True)
    if "\n".join(c["text"] for c in chunks) != base.render_lines(units):
        raise ValueError("Chunks do not reconstruct the ordered source text.")
    if any(a not in nodes or b not in nodes for a, _, b in edges):
        raise ValueError("Dangling graph edge")
    run_id = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    directory = base.DEFAULT_OUTPUT / METHOD / run_id
    directory.mkdir(parents=True, exist_ok=False)
    metadata = dict(strategy=METHOD, run_id=run_id, annotation_sha256=base.sha256_file(ANNOTATIONS),
                    source_files=files, chunk_count=len(chunks))
    counts = dict(Counter(n["type"] for n in nodes.values()))
    graph = dict(run_id=run_id, nodes=list(nodes.values()),
                 edges=[dict(source=a, relation=r, target=b) for a, r, b in sorted(edges)])
    summary = dict(strategy=METHOD, run_id=run_id, source_files=len(files), input_lines=len(units),
                   chunk_count=len(chunks), graph_nodes=counts, graph_edges=len(edges),
                   review_note_count=sum(bool(c["review_note"]) for c in chunks),
                   cross_file_chunks=sum(c["crosses_source_file_boundary"] for c in chunks),
                   max_words=max(c["whitespace_word_count"] for c in chunks))
    for name, value in [("chunks.json", dict(**metadata, chunks=chunks)), ("graph.json", graph),
                        ("strategy_summary.json", summary)]:
        (directory / name).write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding="utf-8")
    (directory / "chunk_preview.md").write_text("\n".join(preview), encoding="utf-8")
    print(f"[4/4] Saved {len(chunks)} passages and {len(edges)} graph links in {directory}.", flush=True)


if __name__ == "__main__":
    main()
