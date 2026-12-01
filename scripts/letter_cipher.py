#!/usr/bin/env python3
"""Periodic additive letter cipher of the Prussian Marine 1870 (A = 0).

Observed sign convention (effective keys; the original key words are not known):
  Berlin -> station : decrypt P = C - K   (L1 ROVER, L3 ROMA)
  station -> Berlin : decrypt P = C + K   (L2 Heldt, 4332 Jachmann, 2318/317 Heldt)

Phase handling:
  default        the key phase restarts at 0 in every group as written
                 (keep the ORIGINAL grouping: 4 letters for ROMA, 5 for ROVER/L1)
  --continuous   the key runs on continuously and spaces are ignored
With 4-letter groups and a 4-letter key both modes give the same result, so the
ROMA dispatches alone do not prove a restart per group.

Usage: letter_cipher.py KEY {+|-} "GROUP GROUP ..." [--continuous]
"""
import sys


def run(key, sign, text, continuous=False):
    k = [ord(c) - 65 for c in key.upper()]

    def shift(ch, i):
        if not ch.isalpha():
            return '?'
        return chr((ord(ch) - 65 + sign * k[i % len(k)]) % 26 + 97)

    if continuous:
        s = ''.join(text.upper().split())
        return ''.join(shift(ch, i) for i, ch in enumerate(s))
    return ' '.join(''.join(shift(ch, i) for i, ch in enumerate(g)) for g in text.upper().split())


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if a != '--continuous']
    key, sg, txt = args[0], args[1], args[2]
    print(run(key, 1 if sg == '+' else -1, txt, '--continuous' in sys.argv))
