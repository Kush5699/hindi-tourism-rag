"""Cross-check evidence metrics against original text and compare equal reading budgets."""

import argparse
import csv
import json
import math
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean

from run_sparse_benchmark import BM25Index


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def check(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", type=Path)
    parser.add_argument("--words", type=int, default=750)
    args = parser.parse_args()
    check(args.words > 0, "The reading budget must be positive")
    summary = read_json(args.run / "run_summary.json")
    query_path = Path(summary["evaluation_file"])
    queries = [json.loads(line) for line in query_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    scored = [q for q in queries if q["answerability"] == "answerable"]
    check(10 in summary["cutoffs"], "This audit requires a benchmark run to depth 10 or more")

    # Give each whitespace word in the original corpus its own position. This
    # retains the exact portion of a boundary line present in a word window.
    words, line_ranges, originals, origins = [], {}, {}, []
    root = Path(summary["corpus_root"])
    for path in sorted(root.glob("mor-*-*-posn-name.txt"), key=lambda p: int(p.name.split("-")[1])):
        for number, text in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
            if text.strip():
                key = (path.name, number)
                start = len(words)
                words.extend(text.split())
                origins.extend([key] * (len(words)-start))
                line_ranges[key] = range(start, len(words))
                originals[key] = text.strip()
    lines = list(line_ranges)
    query_gold = {}
    quote_count = 0
    for q in scored:
        gold = {}
        for span in q["evidence"]:
            keys = [(span["source_file"], n) for n in range(span["line_start"], span["line_end"]+1)]
            text = " ".join(originals[k] for k in keys)
            check(text.split() == span["quote"].split(), f"Evidence quote mismatch in {q['query_id']}")
            gold.update((k, set(line_ranges[k])) for k in keys)
            quote_count += 1
        check(gold, f"Missing evidence in {q['query_id']}")
        query_gold[q["query_id"]] = gold

    published = {(r["chunking_strategy"], r["ranker"], r["query_id"]): r
                 for r in read_csv(args.run / "per_query_metrics.csv")}
    published_ranks = defaultdict(list)
    for row in read_csv(args.run / "ranked_results.csv"):
        published_ranks[row["chunking_strategy"], row["ranker"], row["query_id"]].append(row["chunk_id"])
    results, details = [], []
    verified = 0
    for strategy, info in summary["chunk_inputs"].items():
        chunks = read_json(info["chunks_json"])["chunks"]
        print(f"Checking original text, word positions and rankings for {strategy} ({len(chunks)} chunks).", flush=True)
        ranges, total_coverage = [], Counter()
        for c in chunks:
            first, last = c["unit_start"]-1, c["unit_end"]-1
            if strategy.startswith("overlap_word_"):
                positions = range(first, last+1)
            else:
                positions = range(line_ranges[lines[first]].start, line_ranges[lines[last]].stop)
            check(c["text"].split() == words[positions.start:positions.stop], f"Text mismatch in {c['chunk_id']}")
            claimed = {(s["source_file"], n) for s in c["source_spans"] for n in range(s["line_start"], s["line_end"]+1)}
            check(claimed == set(origins[positions.start:positions.stop]), f"Source spans differ in {c['chunk_id']}")
            ranges.append(positions)
            total_coverage.update(positions)
        check(len(total_coverage) == len(words), f"Missing corpus words in {strategy}")
        if strategy.startswith("destination_topic_hiner") or strategy == "manual_destination_topic":
            check(max(total_coverage.values()) == 1, f"Repeated words in {strategy}")
        index = BM25Index(chunks)
        for ranker in summary["rankers"]:
            rows = []
            for q in scored:
                qid = q["query_id"]
                ranked = index.rank(q["query"], ranker, len(chunks))
                key = (strategy, ranker, qid)
                ids = [chunks[r.doc_index]["chunk_id"] for r in ranked[:summary["ranked_results_depth"]]]
                check(ids == published_ranks[key], f"Different ranking for {key}")
                gold = query_gold[qid]
                seen, first_hit, used, top_ten_words = set(), 0, 0, 0
                budget_seen = set()
                for rank, item in enumerate(ranked, 1):
                    positions = ranges[item.doc_index]
                    if rank <= 10:
                        top_ten_words += len(positions)
                    take = min(len(positions), args.words-used)
                    budget_seen.update(positions[:take])
                    used += take
                    if rank <= max(summary["cutoffs"]):
                        seen.update(positions)
                        touched = sum(not seen.isdisjoint(required) for required in gold.values())
                        if touched and not first_hit:
                            first_hit = rank
                        if rank in summary["cutoffs"]:
                            calculated = dict(evidence_hit=int(bool(touched)), evidence_line_recall=touched/len(gold),
                                              complete_evidence=int(touched == len(gold)), mrr=1/first_hit if first_hit else 0)
                            for name, value in calculated.items():
                                check(math.isclose(value, float(published[key][f"{name}@{rank}"])), f"{key} {name}@{rank} mismatch")
                                verified += 1
                        if rank == 10:
                            whole_at_ten = sum(required <= seen for required in gold.values())
                    if used == args.words and rank >= max(summary["cutoffs"]):
                        break
                check(len(ranked) >= max(summary["cutoffs"]), f"Too few candidates for this audit in {key}")
                rows.append(dict(strategy=strategy, ranker=ranker, query_id=qid, gold_lines=len(gold),
                                 full_lines_at_10=whole_at_ten, full_line_recall_at_10=whole_at_ten/len(gold),
                                 words_at_10=top_ten_words, budget_used=used,
                                 full_line_recall_at_budget=sum(r <= budget_seen for r in gold.values())/len(gold)))
            details.extend(rows)
            results.append(dict(strategy=strategy, ranker=ranker, query_count=len(rows),
                                mean_words_at_10=mean(r["words_at_10"] for r in rows),
                                min_budget_used=min(r["budget_used"] for r in rows),
                                full_line_recall_at_10=mean(r["full_line_recall_at_10"] for r in rows),
                                full_line_recall_at_budget=mean(r["full_line_recall_at_budget"] for r in rows)))
    report = dict(corpus_files=len({k[0] for k in lines}), source_lines=len(lines), source_words=len(words),
                  verified_evidence_quotes=quote_count, verified_per_query_metric_cells=verified,
                  word_budget=args.words, results=results)
    (args.run / "recall_audit.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    with (args.run / "recall_audit_per_query.csv").open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(details[0]))
        writer.writeheader()
        writer.writerows(details)
    print(f"Verified {quote_count} evidence quotes and {verified} per-question metric values. Saved audit in {args.run}.")


if __name__ == "__main__":
    main()
