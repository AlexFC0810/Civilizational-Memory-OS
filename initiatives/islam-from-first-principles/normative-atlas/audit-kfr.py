"""Audit the k-f-r inventory, selected intersections and translation alignments."""
from collections import Counter
import argparse
import csv
import hashlib
from pathlib import Path
import re
import runpy

HERE = Path(__file__).resolve().parent
BASE = runpy.run_path(str(HERE / 'build-coverage.py'))
# Fingerprint of sorted coordinate + QAC form key, before any editorial annotation.
SOURCE_MAP = '646d45d9b241ac92535cb1a9b5d96e35e016801bdbfed58fb7b9abc9bac79f73'
FORMS = dict(zip('I II IV kafir kafur-camphor kaffar kaffara kufr kufran kufur kafur kawafir kafirun kafira'.split(),
                 (289, 14, 1, 27, 1, 5, 4, 37, 1, 3, 12, 1, 129, 1)))
# Quranic Arabic Corpus dictionary controls, q=ktm and q=$kr. Locations only.
KTM = """2:33:22 2:42:5 2:72:10 2:140:21 2:146:11 2:159:3 2:174:3 2:228:10 2:283:22 2:283:25 3:71:7 3:167:33 3:187:11 4:37:6 4:42:12 5:61:16 5:99:11 5:106:45 21:110:8 24:29:17 40:28:7""".split()
SHKR = """2:52:8 2:56:7 2:152:3 2:172:9 2:185:44 2:243:28 3:123:10 4:147:6 5:6:61 5:89:45 7:10:11 7:58:17 8:26:19 10:60:19 12:38:26 14:7:5 14:37:26 16:14:21 16:78:15 16:114:7 22:36:27 23:78:10 27:19:9 27:40:25 27:40:29 27:40:31 27:73:10 28:73:13 29:17:24 30:46:17 31:12:6 31:12:9 31:12:11 31:14:13 32:9:14 34:15:15 35:12:28 36:35:8 36:73:6 39:7:12 40:61:20 45:12:14 46:15:25 54:35:7 56:70:6 67:23:12 34:13:15 25:62:13 76:9:10 14:5:21 17:3:9 31:31:19 34:13:19 34:19:19 35:30:8 35:34:11 42:23:29 42:33:15 64:17:11 2:158:23 3:144:27 3:145:24 4:147:10 6:53:15 6:63:17 7:17:15 7:144:14 7:189:29 10:22:41 16:121:1 21:80:10 39:66:6 76:3:5 17:19:12 76:22:8""".split()


def check(ok, why):
    if not ok:
        raise ValueError(why)


def read(path):
    with path.open(encoding='utf8', newline='') as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    check(all(None not in r and all(x and x.strip() for x in r.values()) for r in rows), 'empty field')
    return rows


def audit(xml, table, align):
    root = BASE['read_checked'](xml, BASE['EXPECTED'])
    words = {s.get('index') + ':' + a.get('index'): [BASE['norm'](w) for w in a.get('text').split()]
             for s in root.findall('sura') for a in s.findall('aya')}
    tokens = {f'{v}:{i}': w for v, ws in words.items() for i, w in enumerate(ws, 1)}
    check(len(words) == 6236, 'address count')
    rows = read(table)
    # Surface check fitted to the locked edition. No general morphological inference.
    found = [k for k, word in tokens.items() if re.search('ك(?:وا|ا)?ف[او]?ر', word)]
    check(len(found) == 525 and found == [r['coordinate'] for r in rows], 'locations or order')
    forms = {r['coordinate']: r['form'] for r in rows}
    check(Counter(forms.values()) == FORMS, 'form totals')
    fingerprint = ''.join(k + ' ' + forms[k] + '\n' for k in sorted(forms))
    check(hashlib.sha256(fingerprint.encode()).hexdigest() == SOURCE_MAP, 'form assignments')
    notes = {}
    for r in rows:
        k = r['coordinate']
        v, i = k.rsplit(':', 1)
        s, a = v.split(':')
        check(re.fullmatch('[PRBGDEXHFC](/[PRBGDEXHFC])?', r['reading']), 'tag ' + k)
        check(r['arabic'] == f'https://quran.com/{s}/{a}' and
              r['morphology'] == f'https://corpus.quran.com/wordmorphology.jsp?location=({k})' and
              r['translations'] == f'https://corpus.quran.com/translation.jsp?chapter={s}&verse={a}', k)
        check(notes.setdefault(v, r['context_note']) == r['context_note'], 'note ' + v)
        if forms[k] == 'II':
            following = words[v][int(i):int(i)+4]
            check(any(w.startswith('عن') for w in following[:2]) and
                  any(w.startswith(('سي','اسو')) for w in following), 'remission frame ' + k)
    check(len(notes) == 465 and len({v.split(':')[0] for v in notes}) == 77, 'distribution')
    print('Root', len(rows), 'verses', len(notes), 'primary emphasis', Counter(r['reading'][0] for r in rows))
    for control, n, pattern, expected in [
        (KTM, 21, 'كتم', '3:167 4:37 4:42 5:61'),
        (SHKR, 75, 'شا?كو?ر', '2:152 5:89 14:7 27:40 31:12 39:7 76:3')]:
        check(n == len(set(control)) == len(control), 'control length')
        check(all(re.search(pattern, tokens[k]) for k in control), 'control form')
        shared = set(notes) & {k.rsplit(':', 1)[0] for k in control}
        check(shared == set(expected.split()), 'intersection')
        print(n, 'control tokens, shared verses', expected)
    aligned = read(align)
    noun = {r['coordinate']: r for r in rows if r['form'] == 'kufr'}
    check([r['coordinate'] for r in aligned] == list(noun), 'alignment locations')
    check(len({k.rsplit(':', 1)[0] for k in noun}) == 34, 'noun addresses')
    for r in aligned:
        base = noun[r['coordinate']]
        check(r['context_note'] == base['context_note'] and r['comparison'] == base['translations'], 'alignment')
    for name in ('sahih_international','pickthall','yusuf_ali'):
        print(name, Counter(r[name] for r in aligned))


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--xml', required=True)
    p.add_argument('--table', type=Path, default=HERE/'kfr-concordance.tsv')
    p.add_argument('--align', type=Path, default=HERE/'kufr-translations.tsv')
    a = p.parse_args()
    audit(a.xml, a.table, a.align)
