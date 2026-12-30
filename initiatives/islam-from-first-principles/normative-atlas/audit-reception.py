"""Reproduce the reception study against the locked Tanzil export. No Arabic text emitted."""
import argparse
import csv
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
BUILD = runpy.run_path(str(HERE / "build-coverage.py"))
SEG = runpy.run_path(str(HERE / "validate-segments.py"))
BATCH = """2:62-62 2:75-75 2:89-89 2:111-112 3:86-86 3:89-89 3:113-115 3:199-199
4:115-115 4:123-125 4:150-152 4:165-165 5:19-19 5:70-70 5:72-74 5:82-86
6:19-19 9:6-6 10:39-39 14:4-4 17:15-15 22:17-17 27:14-14 29:46-46 41:26-26
47:25-25 47:32-32 60:8-9 67:8-11 98:1-8""".split()
# Seed verse, first and last one-based word, complete ordered hit list.
TESTS = [
    ("2:89", 20, 20, "2:89 5:83"),
    ("2:62", 8, 14, "2:62 5:69"),
    ("2:112", 3, 7, "2:112 4:125"),
    ("2:62", 16, 24, "2:62 2:262 2:274 2:277"),
    ("2:62", 16, 18, "2:62 2:262 2:274 2:277 3:199"),
    ("29:47", 15, 18, "29:47 29:49 31:32"),
]
# These four surface forms cover the QAC j-H-d (ج ح د) entry in this export only.
FORMS = {"يَجْحَدُونَ", "يَجْحَدُ", "جَحَدُوا۟", "وَجَحَدُوا۟"}


def require(value, message):
    if not value:
        raise ValueError(message)


def rows(path):
    with path.open(encoding="utf8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def hits(text, span):
    return [v for v, words in text.items() for i in range(len(words) - len(span) + 1)
            if words[i:i+len(span)] == span]


def audit(xml, table):
    root = BUILD["read_checked"](xml, BUILD["EXPECTED"])
    text = {s.get("index") + ":" + a.get("index"): a.get("text").split()
            for s in root.findall("sura") for a in s.findall("aya")}
    require(len(text) == 6236, "address count")
    coords = [f"{v}:{i}" for v, ws in text.items()
              for i, w in enumerate(ws, 1) if w in FORMS]
    links = rows(table)
    require(len(coords) == 12 and coords == [r["coordinate"] for r in links], "denial inventory")
    synopses = {r["verse_id"] for r in rows(HERE / "draft-verse-records.tsv")}
    for row in links:
        loc = row["coordinate"]
        v = loc.rsplit(":", 1)[0]
        require(None not in row and all(x and x.strip() for x in row.values()), "empty field")
        require(v in synopses and row["arabic"] == "https://quran.com/" + v.replace(":", "/")
                and row["morphology"] == f"https://corpus.quran.com/wordmorphology.jsp?location=({loc})",
                "context or link " + loc)
    print("Denial coordinates", coords)
    for v, first, last, expected in TESTS:
        result = hits(text, text[v][first-1:last])
        require(result == expected.split(), f"{v}:{first}-{last}: {result}")
        require(set(result) <= synopses, "missing context")
        print("Exact", v, first, last, result)
    # Separate normalized test. The two vocalized spans differ. No modified text is output.
    plain = {v: [BUILD["norm"](word) for word in words] for v, words in text.items()}
    require(text["47:25"][5:11] != text["47:32"][9:15], "unexpected spelling")
    result = hits(plain, plain["47:25"][5:11])
    require(result == ["47:25", "47:32"], "normalized clarity test")
    print("Normalized", result)
    expected = SEG["addresses"](BATCH)
    result = SEG["validate"](HERE / "atomic-segments-reception.tsv", expected, xml)
    require((len(expected), result["draft_segments"], result["word_positions"]) == (54, 208, 936),
            "batch dimensions")
    print(result)
    seen = set()
    for path in sorted(HERE.glob("atomic-segments-*.tsv")):
        group = {r["segment_id"].rsplit(":", 1)[0] for r in rows(path)}
        require(not seen & group and group <= synopses, f"overlap or missing context in {path}")
        seen.update(group)
    index = json.loads((HERE / "coverage-index.json").read_text(encoding="utf8"))
    require(index["source_sha256"] == BUILD["EXPECTED"], "index source")
    drafts = {f"{s}:{v}" for s, chapter in enumerate(index["surahs"], 1)
              for v, status in enumerate(chapter, 1) if status[0] == "D"}
    require(drafts == synopses, "draft index mismatch")
    print("All distinct segmented addresses", len(seen))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--xml", required=True)
    parser.add_argument("--table", type=Path, default=HERE / "jahd-concordance.tsv")
    args = parser.parse_args()
    audit(args.xml, args.table)
