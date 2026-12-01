#!/usr/bin/env python3
"""Periodic additive letter cipher of the Prussian Marine 1870 (A=0, 4-letter groups,
key phase restarts at 0 in every group).

  Berlin -> station : C = P + K   (decrypt P = C - K)
  station -> Berlin : C = P - K   (decrypt P = C + K)   e.g. Heldt 2318/317, Jachmann 4332

Usage: letter_cipher.py KEY {+|-} "GROUP GROUP ..."
  KEY  e.g. ROMA, ROVER;  '+' adds the key (station dispatches), '-' subtracts it.
"""
import sys

def run(key, sign, text):
    k = [ord(c) - 65 for c in key.upper()]
    out = []
    for g in text.upper().split():
        s = ''
        for i, ch in enumerate(g):
            s += chr((ord(ch) - 65 + sign * k[i % len(k)]) % 26 + 97) if ch.isalpha() else '?'
        out.append(s)
    return ' '.join(out)

if __name__ == '__main__':
    key, sg, txt = sys.argv[1], sys.argv[2], sys.argv[3]
    print(run(key, 1 if sg == '+' else -1, txt))
