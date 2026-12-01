#!/usr/bin/env python3
"""Language-model search for doubtful letter readings in Heldt's dispatch
BArch RM 1/2318/317 (ROMA, P = C + K, A = 0).

What the script does
  1. builds a German letter-trigram model from wordfreq (deterministic);
  2. for every cipher position allows the read letter plus its known handwriting
     confusions (table CONFUSIONS, symmetric) - each confusion costs PENALTY;
     an illegible position ('?') allows all 26 letters at cost ILLEGIBLE;
  3. runs an EXACT Viterbi search over trigram states (no beam pruning);
  4. compares the result with the published candidate (verify_heldt_2318_317.py):
       - reachability: is every candidate letter allowed by the confusion model?
       - agreement: how many positions of the automatic result equal the candidate?
       - scores: model score of the automatic result vs. the candidate.

The automatic result is a proposal; the published candidate was fixed from the
contemporary margin decipherment and is NOT expected to equal the Viterbi optimum.
Exit status 0 = candidate reachable under the confusion model, 1 = not reachable.

Requirements: see requirements.txt (numpy, wordfreq).
Usage: python3 viterbi_heldt_2318_317.py [--penalty 3.0] [--illegible 1.0]
"""
import argparse
import os
import sys

import numpy as np
from wordfreq import top_n_list, word_frequency

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verify_heldt_2318_317 import CANDIDATE, K, READING  # noqa: E402

# Handwriting confusions observed in the 1870 letter dispatches (4332, L2, 2318/317).
# Pairs are applied in both directions.
CONFUSION_PAIRS = [
    'AQ', 'AO', 'AU', 'AC', 'QO', 'QG', 'OC', 'UN', 'UW',   # round letters
    'RK', 'RS', 'RB', 'KB', 'SD', 'SG', 'ST', 'DB',          # R/K/S/B family, S/T, D/B
    'IJ', 'IF', 'IT', 'IS', 'JF', 'FT', 'FP', 'FC',          # I/J family
    'CE', 'CL', 'EL', 'NH', 'NM', 'HK', 'WM', 'WN',          # C/E, N/H ...
    'PQ', 'ZL', 'ZQ',
]


def confusions():
    table = {chr(c): {chr(c)} for c in range(65, 91)}
    for a, b in CONFUSION_PAIRS:
        table[a].add(b)
        table[b].add(a)
    return table


def norm(w):
    w = w.lower().replace('ä', 'ae').replace('ö', 'oe').replace('ü', 'ue').replace('ß', 'ss')
    return ''.join(c for c in w if 'a' <= c <= 'z')


def trigram_model(n_words=40000):
    T = np.full((26, 26, 26), 0.02)
    top = [(norm(w), word_frequency(w, 'de')) for w in top_n_list('de', n_words)]
    for s, f in top:
        for i in range(len(s) - 2):
            T[ord(s[i]) - 97, ord(s[i + 1]) - 97, ord(s[i + 2]) - 97] += f
    for w1, f1 in top[:500]:                      # word junctions (text has no spaces)
        for w2, f2 in top[:500]:
            s = w1[-2:] + w2[:2]
            if len(s) == 4:
                for i in range(2):
                    T[ord(s[i]) - 97, ord(s[i + 1]) - 97, ord(s[i + 2]) - 97] += f1 * f2 * 60
    return np.log(T / T.sum(2, keepdims=True))


def options(reading, conf, penalty, illegible):
    """per position: {plain letter: (cipher letter, cost)}"""
    out = []
    for i, ch in enumerate(reading):
        k = K[i % 4]
        opts = {}
        alts = [chr(x) for x in range(65, 91)] if ch == '?' else sorted(conf[ch])
        for alt in alts:
            p = chr((ord(alt) - 65 + k) % 26 + 97)
            cost = -illegible if ch == '?' else (0.0 if alt == ch else -penalty)
            if p not in opts or opts[p][1] < cost:
                opts[p] = (alt, cost)
        out.append(opts)
    return out


def viterbi(opts, T):
    """exact search; state = last two plaintext letters"""
    states = {('', ''): (0.0, None)}
    back = []
    for o in opts:
        nxt = {}
        for (a, b), (sc, _) in states.items():
            for p, (_, cost) in o.items():
                s = sc + cost + (T[ord(a) - 97, ord(b) - 97, ord(p) - 97] if a else 0.0)
                key = (b, p)
                if key not in nxt or nxt[key][0] < s:
                    nxt[key] = (s, (a, b))
        back.append(nxt)
        states = nxt
    key = max(states, key=lambda k: states[k][0])
    best = states[key][0]
    letters = []
    for step in reversed(back):
        letters.append(key[1])
        key = step[key][1]
    return ''.join(reversed(letters)), best


def path_score(plain, opts, T):
    sc = 0.0
    for i, p in enumerate(plain):
        if p not in opts[i]:
            return None
        sc += opts[i][p][1]
        if i >= 2:
            sc += T[ord(plain[i - 2]) - 97, ord(plain[i - 1]) - 97, ord(p) - 97]
    return sc


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--penalty', type=float, default=3.0)
    ap.add_argument('--illegible', type=float, default=1.0)
    a = ap.parse_args()

    reading = READING.replace(' ', '')
    conf = confusions()
    opts = options(reading, conf, a.penalty, a.illegible)
    T = trigram_model()

    auto, auto_score = viterbi(opts, T)
    unreachable = [(i, reading[i], CANDIDATE[i]) for i in range(len(reading))
                   if CANDIDATE[i] not in opts[i]]
    cand_score = path_score(CANDIDATE, opts, T)
    agree = sum(x == y for x, y in zip(auto, CANDIDATE))

    print('automatic :', auto)
    print('candidate :', CANDIDATE)
    print('diff      :', ''.join('.' if x == y else '^' for x, y in zip(auto, CANDIDATE)))
    print(f'agreement : {agree}/{len(reading)} positions')
    print(f'score     : automatic {auto_score:.1f}  candidate '
          + ('unreachable' if cand_score is None else f'{cand_score:.1f}'))
    if unreachable:
        print('NOT REACHABLE under the confusion model:')
        for i, r, p in unreachable:
            print(f'  pos {i} (group {i // 4 + 1}): read {r}, candidate plain {p}')
        sys.exit(1)
    print('candidate reachable under the confusion model: OK')


if __name__ == '__main__':
    main()
