#!/usr/bin/env python3
"""Structural checks for draft atomic segment batches, not semantic or specialist review."""
import argparse
import csv
import re
from collections import Counter, defaultdict
from pathlib import Path

FIELDS = (
    "segment_id", "word_start", "word_end", "verse_word_count", "roles",
    "domains", "speaker_addressee", "working_gloss", "scope_countertext",
    "crosslinks", "arabic_display", "morphology_source", "review_state",
)
def require(ok, message):
    if not ok:
        raise ValueError(message)

def addresses(ranges):
    result = set()
    for s in ranges:
        match = re.fullmatch(r"(\d+):(\d+)-(\d+)", s)
        require(match, f"Invalid range: {s}")
        ch, low, high = map(int, match.groups())
        require(1 <= ch <= 114 and 1 <= low <= high, f"Invalid range: {s}")
        result.update(f"{ch}:{i}" for i in range(low, high + 1))
    return result

def validate(path, expected, xml=None):
    if xml is not None:
        import runpy
        atlas = runpy.run_path(str(Path(__file__).with_name("build-coverage.py")))
        root = atlas["read_checked"](xml, atlas["EXPECTED"])

    with Path(path).open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        require(tuple(reader.fieldnames or ()) == FIELDS, "Unexpected TSV header")
        rows = list(reader)
    require(rows, "Empty segment batch")
    seen = set()
    by_verse = defaultdict(list)
    for row in rows:
        require(None not in row and all(row.get(k) for k in FIELDS), "Missing/extra field")
        sid = row["segment_id"]
        require(sid not in seen, f"Duplicate ID: {sid}")
        seen.add(sid)
        match = re.fullmatch(r"(\d+):(\d+):(\d{2,})", sid)
        require(match, f"Invalid segment ID: {sid}")
        ch, v, ordinal = match.groups()
        verse = f"{ch}:{v}"
        start, end, count = (int(row[x]) for x in ("word_start", "word_end", "verse_word_count"))
        require(1 <= start <= end <= count, f"Invalid span: {sid}")
        require(row["arabic_display"] == f"https://quran.com/{ch}/{v}", f"Arabic link mismatch: {sid}")
        require(row["morphology_source"] == f"https://corpus.quran.com/wordbyword.jsp?chapter={ch}&verse={v}", f"Morphology link mismatch: {sid}")
        require(row["review_state"] == "draft_text_locators_checked", f"Not a first-pass draft: {sid}")
        by_verse[verse].append((int(ordinal), start, end, count))
    require(set(by_verse) == expected, f"Verse discrepancy: missing {sorted(expected-set(by_verse))}; extra {sorted(set(by_verse)-expected)}")
    total_words = 0
    for verse, spans in by_verse.items():
        spans.sort()
        counts = {s[3] for s in spans}
        require(len(counts) == 1, f"Inconsistent source count: {verse}")
        count = counts.pop()
        if xml is not None:
            chapter, number = verse.split(":")
            node = root.find(f"sura[@index='{chapter}']/aya[@index='{number}']")
            require(node is not None, f"Missing verse in pinned XML: {verse}")
            require(count == len(node.attrib["text"].split()), f"Pinned word count differs: {verse}")
        require([s[0] for s in spans] == list(range(1, len(spans)+1)), f"Noncontiguous ordinal: {verse}")
        positions = [p for _, a, b, _ in spans for p in range(a, b+1)]
        require(positions == list(range(1, count+1)), f"Gap/overlap in partition: {verse}")
        total_words += count
    return {"verse_addresses": len(by_verse), "draft_segments": len(rows), "word_positions": total_words,
            "segments_by_surah": dict(Counter(r["segment_id"].split(":")[0] for r in rows)),
            "status": ("structure and pinned word counts pass; interpretation unreviewed" if xml is not None else
                       "structural pass only; source counts and interpretation require independent review")}

if __name__ == "__main__":
    import json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tsv")
    parser.add_argument("--expect", action="append", required=True, help="Expected inclusive range e.g. 83:1-36, repeatable")
    parser.add_argument("--xml", help="Also verify counts against the pinned Tanzil XML, without normalization")
    args = parser.parse_args()
    print(json.dumps(validate(args.tsv, addresses(args.expect), args.xml), indent=2))
