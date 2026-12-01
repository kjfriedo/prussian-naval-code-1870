#!/usr/bin/env python3
"""Check that assigned code values increase alphabetically with the group number
(one-part code). Prints inversions. Usage: check_alphabetic_order.py data/codebook-v4.tsv"""
import csv, sys, unicodedata

def key(w):
    w = w.lower().replace('ä', 'a').replace('ö', 'o').replace('ü', 'u').replace('ß', 'ss')
    return ''.join(c for c in unicodedata.normalize('NFKD', w) if c.isalpha())

rows = []
with open(sys.argv[1], encoding='utf-8') as f:
    for r in csv.DictReader(f, delimiter='\t'):
        v = (r.get('value') or '').strip()
        n = int(r['group'])
        if v and n >= 300 and not v.startswith('-') and r['group'] not in ('16428',):
            rows.append((n, v, key(v.split('/')[0].split('(')[0])))
rows.sort()
inv = [(a, b) for a, b in zip(rows, rows[1:]) if a[2] > b[2]]
print(f'{len(rows)} entries, {len(inv)} inversions')
for a, b in inv:
    print(f'  {a[0]} {a[1]!r}  >  {b[0]} {b[1]!r}')
