"""Recheck the v0.7 lexical map and exact phrases on the pinned XML. No Arabic emitted."""
from collections import Counter, defaultdict
from pathlib import Path
import argparse
import csv
import json
import re
import runpy

HERE = Path(__file__).resolve().parent
BASE = runpy.run_path(str(HERE / 'build-coverage.py'))
SEG = runpy.run_path(str(HERE / 'validate-segments.py'))
RANGES = ('2:148-148 3:50-52 3:81-85 5:42-50 5:68-69 6:165-165 8:72-72 9:12-12 '
          '16:91-95 24:25-25 24:55-55 33:7-8 42:8-8 42:13-15 42:21-21 45:16-18').split()

# Surface checks for this exact export, adapted after inspecting QAC coordinates.
# Do not reuse as a general stemmer. In particular, bi-dinarin (3:75) is currency.
FORMS = {
    'din': r'^(?:بِ|وَ)?(?:ٱل|لِل)?دّ?ِين(?!َار)',
    'dayn': r'^(?:بِ)?دَيْنٍ$',
    'verb-I': r'^يَدِينُونَ$',
    'verb-VI': r'^تَدَايَنتُم$',
    'madin': r'^(?:لَمَدِينُونَ|مَدِينِينَ)$',
    'mithaq': r'مّ?ِيثَٰق',
    'ahd': r'عَهْد',
    'milla': r'مّ?ِلَّ[ةت]',
    'sharaa': r'^شَرَعَ?$|^شَرَعُوا۟$',
    'shir_a': r'^شِرْعَةً$',
    'sharia': r'^شَرِيعَةٍ$',
    'minhaj': r'^وَمِنْهَاجًا$',
}
COUNTS = dict(zip(FORMS, (92, 5, 1, 1, 2, 25, 29, 15, 2, 1, 1, 1)))
# Seed, one-based inclusive start and end, all expected verse hits (one per verse).
ECHOES = [
    ('42:14', 3, 10, '3:19 42:14 45:17'),
    ('42:15', 6, 8, '5:48 5:49 42:15'),
    ('5:48', 30, 36, '5:48 16:93'),
    ('5:48', 37, 40, '5:48 6:165'),
    ('5:48', 41, 42, '2:148 5:48'),
    ('33:7', 16, 17, '4:21 4:154 33:7'),
    ('42:13', 3, 4, '42:13 42:21'),
]

def require(test, msg):
    if not test:
        raise ValueError(msg)

def read(path):
    with path.open(encoding='utf8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))

def audit(xml, table):
    root = BASE['read_checked'](xml, BASE['EXPECTED'])
    text = {s.get('index') + ':' + a.get('index'): a.get('text').split()
            for s in root.findall('sura') for a in s.findall('aya')}
    require(len(text) == 6236, 'verse count')
    tokens = {f'{v}:{i}': word for v, words in text.items() for i, word in enumerate(words, 1)}
    coords, labels, seen = defaultdict(set), Counter(), set()
    for r in read(table):
        require(None not in r and all(x and x.strip() for x in r.values()), 'missing field')
        key, loc, tag = r['lemma_key'], r['coordinate'], r['reading']
        require(key in FORMS and loc in tokens and loc not in seen, 'bad coordinate or key ' + loc)
        seen.add(loc)
        coords[key].add(loc)
        v = loc.rsplit(':', 1)[0]
        require(r['arabic'] == 'https://quran.com/' + v.replace(':', '/') and
                r['morphology'] == f'https://corpus.quran.com/wordmorphology.jsp?location=({loc})',
                'link mismatch ' + loc)
        if key == 'din':
            require(re.fullmatch(r'[JDNAL](/[JDNAL])?', tag), 'reading ' + loc)
            labels[tag[0]] += 1
        else:
            require(tag == '-', 'non-din reading ' + loc)
    for key, pattern in FORMS.items():
        reg = re.compile(pattern)
        matches = {loc for loc, word in tokens.items() if reg.search(word)}
        require(len(coords[key]) == COUNTS[key] and matches == coords[key],
                f'{key} mismatch {matches ^ coords[key]}')
    require(tokens['24:25:4'] == tokens['24:55:18'], 'paired spelling')
    day = [r for r in coords['din'] if int(r.split(':')[2]) > 1 and
           'يَوْم' in text[r.rsplit(':',1)[0]][int(r.split(':')[2])-2]]
    require(len(day) == 13, 'day construction')
    verses = {k: {x.rsplit(':', 1)[0] for x in s} for k, s in coords.items()}
    d = verses['din']
    require(len(d) == 82 and len({v.split(':')[0] for v in d}) == 40, 'distribution')
    require(d & verses['mithaq'] == {'8:72'} and d & verses['ahd'] == {'9:12'} and
            d & verses['milla'] == {'4:125','6:161','22:78'}, 'co-occurrences')
    require('5:48' not in d and not {'42:13', '5:48'} & (verses['mithaq'] | verses['ahd']), 'focus terms')
    print('Locations', len(seen), 'verses', len(set.union(*verses.values())), 'counts', COUNTS)
    print('Primary editorial readings', dict(labels), 'after yawm', len(day))
    for v, start, end, expected in ECHOES:
        phrase = text[v][start-1:end]
        hits = [a for a, words in text.items() for i in range(len(words)-len(phrase)+1)
                if words[i:i+len(phrase)] == phrase]
        require(hits == expected.split(), f'{v}:{start} hits {hits}')
        print(v, start, end, hits)
    expected = SEG['addresses'](RANGES)
    require(expected <= {r['verse_id'] for r in read(HERE/'draft-verse-records.tsv')}, 'missing synopsis')
    print(SEG['validate'](HERE/'atomic-segments-din.tsv', expected, xml))
    index = json.loads((HERE/'coverage-index.json').read_text(encoding='utf8'))
    require(index['source_sha256'] == BASE['EXPECTED'], 'stale coverage source')
    for v in d:
        s, i = map(int, v.split(':'))
        require(index['surahs'][s-1][i-1][0] in 'DPT', 'missing context '+v)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--xml', required=True)
    parser.add_argument('--table', type=Path, default=HERE/'din-concordance.tsv')
    args = parser.parse_args()
    audit(args.xml, args.table)
