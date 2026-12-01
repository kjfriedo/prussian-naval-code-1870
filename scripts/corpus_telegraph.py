#!/usr/bin/env python3
"""Domain corpus of 1870/71 military German (official war telegrams + staff memoir).

Files in data/corpus/ (public domain, see data/corpus/README.md). Normalisation is
the same as for the telegrams and ELTeC: lower case, ä->ae, ö->oe, ü->ue, ß->ss,
ſ->s, only a-z kept, no word spaces.  text_path() writes one line per source text
into the cache and returns its path.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from corpus_eltec import CACHE, norm  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ['kriegsdepeschen_1870_71.txt', 'verdy_im_grossen_hauptquartier_1870_71.txt']


def text_path():
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, 'telegraph-1870-71.txt')
    with open(path, 'w') as f:
        for fn in FILES:
            f.write(norm(open(os.path.join(ROOT, 'data', 'corpus', fn), encoding='utf-8').read()) + '\n')
    return path


if __name__ == '__main__':
    p = text_path()
    for fn, line in zip(FILES, open(p)):
        print(f'{fn:45s} {len(line) - 1:9d} letters')
