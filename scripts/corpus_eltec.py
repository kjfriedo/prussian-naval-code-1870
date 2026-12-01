#!/usr/bin/env python3
"""19th-century German training text for the letter models.

Source: ELTeC-deu (European Literary Text Collection, German), CC BY 4.0,
https://github.com/COST-ELTeC/ELTeC-deu - pinned to commit COMMIT below.

Selection (fixed, reproducible):
  * reference year 1850-1895 (around 1870)
  * historical orthography: share of old spellings (Theil, Thür, Noth, thun,
    Thal, Rath, giebt, Muth ...) among old+new variants >= 0.6
  -> 21 novels, about 16.6 million letters

Normalisation as in the telegrams: lower case, ä->ae, ö->oe, ü->ue, ß->ss,
ſ->s, everything except a-z removed (no word spaces).

The corpus is downloaded on first use into CACHE (not part of this repository).
Usage: corpus_eltec.py   (prints the selection and writes the cache)
"""
import csv
import os
import re
import subprocess

REPO = 'https://github.com/COST-ELTeC/ELTeC-deu'
COMMIT = 'dd1529ae19fda711fa23c908f86bfa6e474e9412'
CACHE = os.path.join(os.path.expanduser('~'), '.cache', 'prussian-naval-code-1870')
YEARS = (1850, 1895)
MIN_OLD_SHARE = 0.6

_OLD = re.compile(r'\b(Theil\w*|Thür\w*|Noth\w*|thun|Thal\w*|Rath\w*|giebt|Muth\w*)\b')
_NEW = re.compile(r'\b(Teil\w*|Tür\w*|Not|Nöte|tun|Tal|Rat|gibt|Mut)\b')
_TAG = re.compile(r'<[^>]+>')


def norm(t):
    t = t.lower().replace('ſ', 's').replace('ä', 'ae').replace('ö', 'oe').replace('ü', 'ue').replace('ß', 'ss')
    return re.sub(r'[^a-z]', '', t)


def _clone():
    d = os.path.join(CACHE, 'ELTeC-deu')
    if not os.path.isdir(os.path.join(d, '.git')):
        os.makedirs(CACHE, exist_ok=True)
        subprocess.run(['git', 'clone', '-q', REPO, d], check=True)
    subprocess.run(['git', '-C', d, 'checkout', '-q', COMMIT], check=True)
    return d


def selection(root):
    meta = csv.DictReader(open(os.path.join(root, 'ELTeC-deu_metadata.tsv'), encoding='utf-8'), delimiter='\t')
    out = []
    for r in sorted(meta, key=lambda r: r['filename']):
        y = int(r['reference-year'])
        if not YEARS[0] <= y <= YEARS[1]:
            continue
        t = open(os.path.join(root, 'level1', r['filename'] + '.xml'), encoding='utf-8').read()
        o, n = len(_OLD.findall(t)), len(_NEW.findall(t))
        if o / (o + n + 1) >= MIN_OLD_SHARE:
            out.append((r['filename'], y, r['author-name'], r['title']))
    return out


def text_path():
    """path of the normalised corpus (one line per novel); built on first use"""
    path = os.path.join(CACHE, f'eltec-deu-{YEARS[0]}-{YEARS[1]}-{COMMIT[:8]}.txt')
    if os.path.exists(path):
        return path
    root = _clone()
    with open(path + '.tmp', 'w') as f:
        for fn, *_ in selection(root):
            t = open(os.path.join(root, 'level1', fn + '.xml'), encoding='utf-8').read()
            f.write(norm(_TAG.sub(' ', t[t.find('<body'):t.rfind('</body>')])) + '\n')
    os.replace(path + '.tmp', path)
    return path


if __name__ == '__main__':
    p = text_path()
    for row in selection(os.path.join(CACHE, 'ELTeC-deu')):
        print('\t'.join(map(str, row)))
    print(p, sum(len(l) - 1 for l in open(p)), 'letters')
