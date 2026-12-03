"""Deterministic destination and topic segmentation of the Hindi tourism corpus."""

from collections import Counter, defaultdict
from datetime import datetime
import json
import re
import unicodedata

import run_chunking as base
from run_hierarchical_topic_linked import TOPIC_FACETS


METHOD = "destination_topic_hiner"
UNKNOWN = "unresolved"
MODEL = "cfilt/HiNER-collapsed-muril-base-cased"
MODEL_REV = "b88260cea1f9cb60dfc73581d041b1cc6e6f4486"
TOKENIZER = "google/muril-base-cased"
TOKENIZER_REV = "afd9f36c7923d54e97903922ff1b260d091d202f"
LIMIT = 180


def norm(text):
    return unicodedata.normalize("NFC", text).replace("।", " ").strip()


def location_spans(units):
    import torch
    from transformers import AutoModelForTokenClassification, AutoTokenizer

    torch.set_num_threads(min(6, torch.get_num_threads()))
    tokenizer = AutoTokenizer.from_pretrained(TOKENIZER, revision=TOKENIZER_REV, use_fast=True)
    model = AutoModelForTokenClassification.from_pretrained(MODEL, revision=MODEL_REV).eval()
    results = []
    with torch.inference_mode():
        for start in range(0, len(units), 16):
            batch = units[start:start+16]
            words = [list(re.finditer(r"\S+", u.text)) for u in batch]
            encoded = tokenizer([[m.group() for m in row] for row in words],
                                is_split_into_words=True, truncation=True,
                                max_length=model.config.max_position_embeddings, padding=True,
                                return_overflowing_tokens=True, return_tensors="pt")
            mapping = encoded.pop("overflow_to_sample_mapping").tolist()
            labels = model(**encoded).logits.argmax(-1).tolist()
            tags = [{} for _ in batch]
            for window, line in enumerate(mapping):
                for word, prediction in zip(encoded.word_ids(window), labels[window]):
                    if word is not None:
                        tags[line].setdefault(word, model.config.id2label[prediction])
            for u, row, predicted in zip(batch, words, tags):
                spans = []
                previous = "O"
                for index, match in enumerate(row):
                    tag = predicted.get(index, "O")
                    if tag in {"B-LOCATION", "I-LOCATION"}:
                        if tag == "I-LOCATION" and previous in {"B-LOCATION", "I-LOCATION"}:
                            spans[-1]["end"] = match.end()
                        else:
                            spans.append(dict(start=match.start(), end=match.end()))
                    previous = tag
                for span in spans:
                    span["text"] = u.text[span["start"]:span["end"]]
                results.append(spans)
            if start % 320 == 0 or start + 16 >= len(units):
                print(f"  HiNER: {start+len(batch)}/{len(units)} lines", flush=True)
    return results


def observe(text, spans):
    line = norm(text)
    scores = {}
    mentions = []
    for span in spans:
        name = norm(span["text"])
        before, after = norm(text[:span["start"]]), norm(text[span["end"]:])
        mentions.append(name)
        # "Pirotan's nearest station is Jamnagar": the station is a connection.
        if re.search(r"निकटतम|नजदीकी|हवाई अड्डा|एयरपोर्ट|रेलवे स्टेशन", before):
            if not re.match(r"(?:का|की|के)\s", after):
                continue
        if re.match(r"से\s+(?:\d|होकर|होते|चल|जाने)", after):
            continue
        value = 4 if not before else 1.5
        if re.match(r"(?:का|की|के|में|जिले|नामक)(?:\s|$)", after):
            value += 2
        scores[name] = max(value, scores.get(name, 0))
    topics = {}
    for label, keywords in TOPIC_FACETS.items():
        hits = sum(bool(re.search(r"(?<![\u0900-\u0963\w])" + re.escape(norm(w)), line))
                   for w in keywords)
        if hits:
            topics[label] = min(5, hits + 1)
    return scores, topics, list(dict.fromkeys(mentions))


def decode(observations, radius, switch_cost):
    """Viterbi: maximize line support minus a penalty for changing labels."""
    previous = {}
    trace = []
    for i, direct in enumerate(observations):
        emission = {UNKNOWN: 0.8 if not direct else 0}
        for j in range(max(0, i-radius), min(len(observations), i+radius+1)):
            weight = 1 if i == j else (0.55 if j < i else 0.30) / abs(i-j)
            for label, value in observations[j].items():
                emission[label] = max(emission.get(label, 0), value * weight)
        best = max(previous, key=previous.get) if previous else None
        current, back = {}, {}
        for label, value in emission.items():
            stay = previous.get(label, float("-inf"))
            switch = previous[best] - switch_cost if best is not None else 0
            back[label] = label if stay >= switch else best
            current[label] = value + max(stay, switch)
        trace.append(back)
        previous = current
    label = max(previous, key=previous.get)
    sequence = []
    for row in reversed(trace):
        sequence.append(label)
        label = row[label]
    return sequence[::-1]


def main():
    print("[1/3] Reading numbered source files.", flush=True)
    units, files = base.load_corpus(base.DEFAULT_CORPUS)
    print(f"[2/3] Detecting locations with {MODEL} on CPU.", flush=True)
    entities = location_spans(units)
    observed = [observe(u.text, spans) for u, spans in zip(units, entities, strict=True)]
    places = decode([o[0] for o in observed], radius=6, switch_cost=3)
    # Topic continuity can only influence lines inside the same destination span.
    topics = []
    start = 0
    for end in range(1, len(units)+1):
        if end == len(units) or places[end] != places[start]:
            topics.extend(decode([o[1] for o in observed[start:end]], radius=3, switch_cost=2))
            start = end

    chunks, links, preview = [], defaultdict(list), ["# Destination and topic candidates", ""]
    start, size, reason = 0, 0, "stream_start"
    for i in range(len(units)+1):
        words = len(units[i].text.split()) if i < len(units) else 0
        boundary = None
        if i == len(units):
            boundary = "end"
        elif i > start:
            if places[i] != places[start]:
                boundary = "destination_change"
            elif topics[i] != topics[start]:
                boundary = "topic_change"
            elif size + words > LIMIT:
                boundary = "size_limit"
        if boundary:
            group = units[start:i]
            chunk = base.make_chunk(strategy=METHOD, number=len(chunks)+1,
                                    text=base.render_lines(group), spans=base.spans_for_lines(group),
                                    unit_start=group[0].index, unit_end=group[-1].index,
                                    topic_boundary_before=reason, exceeds_soft_limit=size > LIMIT)
            chunk.update(destination=places[start], topic=topics[start],
                         label_status="algorithm_candidate",
                         line_decisions=[dict(line=u.line_number, source_file=u.source_file,
                                              mentioned_places=observed[j][2],
                                              location_spans=entities[j],
                                              destination_cues=observed[j][0], topic_cues=observed[j][1])
                                         for j, u in enumerate(group, start)])
            chunks.append(chunk)
            if places[start] != UNKNOWN:
                links[places[start]].append(chunk["chunk_id"])
            source = ", ".join(f"{s['source_file']} L{s['line_start']}-{s['line_end']}"
                               for s in chunk["source_spans"])
            preview.extend([f"## {chunk['chunk_id']} | {places[start]} | {topics[start]}",
                            f"{source} | {reason} | {size} words", "", chunk["text"], ""])
            start, size, reason = i, 0, boundary
        size += words
    run_id = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    directory = base.DEFAULT_OUTPUT / METHOD / run_id
    directory.mkdir(parents=True)
    summary = dict(strategy=METHOD, run_id=run_id, source_files=len(files), input_lines=len(units),
                   chunk_count=len(chunks), destination_groups=len(links),
                   unresolved_destination_lines=places.count(UNKNOWN), unresolved_topic_lines=topics.count(UNKNOWN),
                   boundary_counts=dict(Counter(c["topic_boundary_before"] for c in chunks)),
                   ner_model=MODEL, model_revision=MODEL_REV, tokenizer=TOKENIZER,
                   tokenizer_revision=TOKENIZER_REV, location_mentions=sum(map(len, entities)))
    for filename, value in (("chunks.json", dict(strategy=METHOD, run_id=run_id, chunks=chunks,
                                                   source_files=files, chunk_count=len(chunks))),
                            ("destination_index.json", links), ("strategy_summary.json", summary)):
        (directory / filename).write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding="utf-8")
    (directory / "chunk_preview.md").write_text("\n".join(preview), encoding="utf-8")
    print(f"[3/3] Saved {len(chunks)} chunks and {len(links)} destination groups in {directory}")
    print(f"Unresolved destinations: {places.count(UNKNOWN)} lines. Unresolved topics: {topics.count(UNKNOWN)} lines.")


if __name__ == "__main__":
    main()
