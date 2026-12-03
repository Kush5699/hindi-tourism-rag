"""Segment the ordered tourism corpus using HiNER mentions and discourse cues."""

import argparse
from collections import Counter, defaultdict
from datetime import datetime
import json
from pathlib import Path
import re
import unicodedata

import run_chunking as base
import run_destination_topic as hiner


METHOD = "destination_topic_hiner_focus"
UNKNOWN = hiner.UNKNOWN
STRIP = " ।॥.,;:!?()[]{}'\"–—-"
FEATURE = r"(?:द्वीप|गुफा|मंदिर|महल|किला|घाटी|उद्यान|अभयारण्य|झील|शहर|गाँव|गांव|बाजार|बाज़ार)"
# Generic inflected site types, used only following a name detected by HiNER.
SITE_FORMS = {"गुफाएँ": "गुफा", "गुफाएं": "गुफा", "गुफाओं": "गुफा", "किले": "किला",
              "किलों": "किला", "मंदिरों": "मंदिर", "द्वीपों": "द्वीप", "झीलों": "झील"}
TOPIC_PATTERNS = {
    label: [re.compile(r"(?<![\u0900-\u0963\w])" + re.escape(hiner.norm(w)) +
                       r"(?:ों|ें|एँ|एं|ीय|ीयों|ियाँ|ियों)?(?![\u0900-\u0963\w])")
            for w in keywords]
    for label, keywords in hiner.TOPIC_FACETS.items()
}


def cached_entities(directory, units, files):
    summary = json.loads((directory / "strategy_summary.json").read_text(encoding="utf-8"))
    for key, expected in (("ner_model", hiner.MODEL), ("model_revision", hiner.MODEL_REV),
                          ("tokenizer", hiner.TOKENIZER), ("tokenizer_revision", hiner.TOKENIZER_REV)):
        if summary.get(key) != expected:
            raise ValueError(f"HiNER cache mismatch for {key}")
    payload = json.loads((directory / "chunks.json").read_text(encoding="utf-8"))
    if payload["source_files"] != files:
        raise ValueError("HiNER cache corpus manifest differs from current files")
    decisions = (d for chunk in payload["chunks"] for d in chunk["line_decisions"])
    result = []
    for u, d in zip(units, decisions, strict=True):
        spans = d["location_spans"]
        if (u.source_file, u.line_number) != (d["source_file"], d["line"]):
            raise ValueError(f"HiNER cache order mismatch at {u}")
        for s in spans:
            if not 0 <= s["start"] < s["end"] <= len(u.text) or u.text[s["start"]:s["end"]] != s["text"]:
                raise ValueError(f"Invalid cached HiNER offset at {u}")
        result.append(spans)
    return result


def surface_key(text):
    # Only orthographic equivalences. Keep meaningful words and modifiers.
    parts = unicodedata.normalize("NFC", text).casefold().strip(STRIP).split()
    if len(parts) > 1:
        parts[-1] = SITE_FORMS.get(parts[-1], parts[-1])
    return "".join(parts)


def short_site_name(name):
    parts = name.strip(STRIP).split()
    if len(parts) >= 2 and re.fullmatch(FEATURE, SITE_FORMS.get(parts[-1], parts[-1])):
        return surface_key(" ".join(parts[:-1]))
    return None


def mention_role(text, span):
    before = hiner.norm(text[:span["start"]]).strip(STRIP)
    after = hiner.norm(text[span["end"]:]).strip(STRIP)
    if text[:span["start"]].rstrip().endswith("(") and text[span["end"]:].lstrip().startswith(")"):
        return "parenthetical", 0
    if re.match(r"(?:से|तक)(?:\s|$)|जैस[ाेी]|की तरह|के समान|की ओर", after):
        return "route_or_comparison", 0
    if re.search(r"(?:निकटतम|नजदीकी).*?(?:अड्डा|स्टेशन)|(?:हवाई अड्डा|रेलवे स्टेशन)$", before):
        return "connection", 0
    if re.match(r"(?:राज्य|जिले|प्रदेश) (?:के|में)|के (?:निकट|पास|समीप)", after):
        return "geographic_context", 0
    if re.search(r"(?:दूरी पर(?: स्थित| विश्व प्रसिद्ध)?|पर स्थित|से घिरा|के नाम से प्रसिद्ध)$", before) or re.match(FEATURE + r"\s+स्थित", after):
        return "introduced_site", 6
    if not before and (not after or re.match(r"^(?:का|की|के|को|में|एक|स्थित)(?:\s|$)|^" + FEATURE, after)):
        return "leading_subject", 4
    if not before:
        return "leading_mention", 3
    if re.match(r"(?:का|की|के|को)(?:\s|$)|^" + FEATURE, after):
        return "possible_subject", 2
    return "mention", 1


def destination_sequence(units, entities):
    rows, spellings = [], defaultdict(Counter)
    for unit, spans in zip(units, entities, strict=True):
        row = []
        for span in spans:
            key = surface_key(span["text"])
            if key:
                role, weight = mention_role(unit.text, span)
                row.append(dict(**span, key=key, role=role, weight=weight))
                spellings[key][span["text"].strip(STRIP)] += 1
        rows.append(row)
    display = {k: counts.most_common(1)[0][0] for k, counts in spellings.items()}
    short = {k: short_site_name(name) for k, name in display.items()}
    support = [{m["key"] for m in row if m["weight"] >= 2} for row in rows]
    current = None
    decisions = []
    for i, row in enumerate(rows):
        candidates = []
        for m in row:
            key, weight = m["key"], m["weight"]
            # A bare name can refer back to the current named site. Never
            # globally join two sites just because their short names coincide.
            if current and key == short[current]:
                key = current
            m["focus_key"] = key
            repeated = sum(key in support[j] for j in range(i+1, min(i+5, len(rows))))
            heading = surface_key(units[i].text) == key
            # A weak mention cannot open a passage on its own. Repetition counts
            # across distinct following lines, never from earlier unrelated articles.
            if weight >= 2 and (heading or weight >= 6 or repeated or key == current or
                                (weight >= 4 and current is None)):
                candidates.append((weight + min(2, repeated)*2 + 4*heading, key))
        best = max(candidates, key=lambda c: (c[0], c[1] == current), default=None)
        if best and best[1] != current:
            current, reason = best[1], "new_subject"
        elif current and any(m["focus_key"] == current and m["weight"] >= 2 for m in row):
            reason = "subject_mentioned"
        else:
            reason = "inherited" if current else "unresolved"
        label = display[current] if current else UNKNOWN
        decisions.append((label, reason, row))
    return decisions


def topic_cues(text):
    line = hiner.norm(text)
    hits = {label: sum(bool(p.search(line)) for p in patterns)
            for label, patterns in TOPIC_PATTERNS.items()}
    return {label: count for label, count in hits.items() if count}


def topic_sequence(cues):
    # Require supporting evidence on two different lines before cutting.
    # Within a destination, unsupported lines inherit the last confirmed facet.
    labels = []
    current = UNKNOWN
    for i, row in enumerate(cues):
        window = cues[i:i+3]
        scores = {k: sum(r.get(k, 0) for r in window) for k in row
                  if sum(k in r for r in window) >= 2}
        if scores:
            best = max(scores, key=lambda k: (scores[k], k == current))
            if current == UNKNOWN or scores[best] > sum(r.get(current, 0) for r in window):
                current = best
        labels.append(current)
    # Give a short introduction the first confirmed facet. If a passage never
    # confirms one, use its strongest observed cue as metadata for the passage.
    first = next((k for k in labels if k != UNKNOWN), None)
    if first is None:
        total = Counter()
        for row in cues:
            total.update(row)
        first = total.most_common(1)[0][0] if total else UNKNOWN
    return [first if k == UNKNOWN else k for k in labels]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reuse-hiner-run", type=Path, help="Reuse verified location offsets from a previous HiNER run.")
    args = parser.parse_args()
    print("[1/4] Reading the ordered Hindi corpus and computing file hashes.", flush=True)
    units, files = base.load_corpus(base.DEFAULT_CORPUS)
    print(f"[2/4] {'Checking saved' if args.reuse_hiner_run else 'Predicting'} HiNER spans for {len(units)} lines in {len(files)} files.", flush=True)
    entities = cached_entities(args.reuse_hiner_run, units, files) if args.reuse_hiner_run else hiner.location_spans(units)
    print("[3/4] Resolving destination focus and local topic changes.", flush=True)
    places = destination_sequence(units, entities)
    cues = [topic_cues(u.text) for u in units]
    topics = []
    start = 0
    for end in range(1, len(units)+1):
        if end == len(units) or places[end][0] != places[start][0]:
            topics.extend(topic_sequence(cues[start:end]))
            start = end
    chunks, links, preview = [], defaultdict(list), ["# HiNER destination and topic chunks", ""]
    start, size, reason = 0, 0, "stream_start"
    for i in range(len(units)+1):
        words = len(units[i].text.split()) if i < len(units) else 0
        boundary = None
        if i == len(units):
            boundary = "end"
        elif i > start:
            if places[i][0] != places[start][0]:
                boundary = "destination_change"
            elif topics[i] != topics[start]:
                boundary = "topic_change"
            elif size + words > hiner.LIMIT:
                boundary = "size_limit"
        if boundary:
            group = units[start:i]
            c = base.make_chunk(strategy=METHOD, number=len(chunks)+1, text=base.render_lines(group),
                                spans=base.spans_for_lines(group), unit_start=group[0].index,
                                unit_end=group[-1].index, topic_boundary_before=reason,
                                exceeds_soft_limit=size > hiner.LIMIT)
            destination = places[start][0]
            c.update(destination=destination, topic=topics[start], label_status="algorithm_candidate",
                     line_decisions=[dict(source_file=units[j].source_file, line=units[j].line_number,
                                          focus_reason=places[j][1], mention_roles=places[j][2],
                                          location_spans=entities[j], topic_cues=cues[j]) for j in range(start,i)])
            chunks.append(c)
            if destination != UNKNOWN:
                links[destination].append(c["chunk_id"])
            source = ", ".join(f"{s['source_file']} L{s['line_start']}-{s['line_end']}" for s in c["source_spans"])
            preview.extend([f"## {c['chunk_id']} | {destination} | {topics[start]}", "",
                            f"{source} | {reason} | {size} words", "", c["text"], ""])
            start, size, reason = i, 0, boundary
        size += words
    run = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    directory = base.DEFAULT_OUTPUT / METHOD / run
    directory.mkdir(parents=True)
    summary = dict(strategy=METHOD, run_id=run, source_files=len(files), input_lines=len(units),
                   chunk_count=len(chunks), destination_groups=len(links),
                   unresolved_destination_lines=sum(p[0] == UNKNOWN for p in places),
                   unresolved_topic_lines=topics.count(UNKNOWN), location_mentions=sum(map(len, entities)),
                   focus_decisions=dict(Counter(p[1] for p in places)),
                   boundary_counts=dict(Counter(c["topic_boundary_before"] for c in chunks)),
                   ner_model=hiner.MODEL, model_revision=hiner.MODEL_REV, tokenizer=hiner.TOKENIZER,
                   tokenizer_revision=hiner.TOKENIZER_REV,
                   ner_cache_run=args.reuse_hiner_run.name if args.reuse_hiner_run else None)
    for name, value in (("chunks.json", dict(strategy=METHOD, run_id=run, source_files=files,
                                             chunk_count=len(chunks), chunks=chunks)),
                        ("destination_index.json", links), ("strategy_summary.json", summary)):
        (directory / name).write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding="utf-8")
    (directory / "chunk_preview.md").write_text("\n".join(preview), encoding="utf-8")
    print(f"[4/4] Saved {len(chunks)} chunks. Boundary counts: {summary['boundary_counts']}\n{directory}", flush=True)


if __name__ == "__main__":
    main()
