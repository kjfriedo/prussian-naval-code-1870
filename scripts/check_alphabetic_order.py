#!/usr/bin/env python3
"""One-part-code consistency check for the reconstructed code book.

Reports, on one and the same selection:
  * adjacent drops      - neighbouring entries (sorted by number) out of alphabetical order
  * pairwise inversions - all pairs (i < j by number) with word_i > word_j
  * LIS                 - length of the longest strictly increasing alphabetical subsequence

Usage: check_alphabetic_order.py data/codebook-v5.tsv [--grades AB] [--min 300] [--exclude 16428,810]
Defaults: grades ABC, groups >= 300, exclusions 16428 (Meteor, after the alphabet) and
810 (Bou-, hypothetical split).  Exclusions are analytical choices, not evidence.
"""
import argparse, bisect, csv, unicodedata


def key(w):
    w = w.lower().replace('ä', 'a').replace('ö', 'o').replace('ü', 'u').replace('ß', 'ss')
    return ''.join(c for c in unicodedata.normalize('NFKD', w) if c.isalpha())


ap = argparse.ArgumentParser()
ap.add_argument('tsv')
ap.add_argument('--grades', default='ABC')
ap.add_argument('--min', type=int, default=300)
ap.add_argument('--exclude', default='16428,810')
a = ap.parse_args()
excl = set(x for x in a.exclude.split(',') if x)

rows = []
with open(a.tsv, encoding='utf-8') as f:
    for r in csv.DictReader(f, delimiter='\t'):
        v = (r.get('value') or '').strip()
        if not v or v.startswith('-') or r['tier'] not in a.grades or r['group'] in excl:
            continue
        n = int(r['group'])
        if n >= a.min:
            rows.append((n, v, key(v.split('/')[0].split('(')[0])))
rows.sort()
ks = [k for _, _, k in rows]
adj = [(x, y) for x, y in zip(rows, rows[1:]) if x[2] > y[2]]
pairs = sum(1 for i in range(len(ks)) for j in range(i + 1, len(ks)) if ks[i] > ks[j])
tails = []
for k in ks:
    p = bisect.bisect_left(tails, k)
    tails[p:p + 1] = [k]
print(f'selection: grades {a.grades}, group >= {a.min}, excluded {sorted(excl)}')
print(f'{len(rows)} entries | adjacent drops {len(adj)} | pairwise inversions {pairs} | strict LIS {len(tails)}')
for x, y in adj:
    print(f'  {x[0]} {x[1]!r}  >  {y[0]} {y[1]!r}')
