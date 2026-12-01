#!/usr/bin/env python3
"""Language-model search for doubtful letter readings in Heldt's dispatch
BArch RM 1/2318/317 (ROMA, P = C + K, A = 0).

What the script does
  1. builds a German letter n-gram model (ngram_model.py): orders 3-4 as dense
     numpy arrays, orders 5-6 as sparse Witten-Bell models; deterministic for a
     given wordfreq version;
  2. for every cipher position allows the read letter plus its known handwriting
     confusions (table CONFUSIONS, symmetric) - each confusion costs PENALTY;
     an illegible position ('?') allows all 26 letters at cost ILLEGIBLE;
  3. runs a Viterbi search over (order-1)-letter states: orders 3-4 exact and
     vectorised in numpy; orders 5-6 sparse over reachable states only, exact
     unless the number of states exceeds --beam (then the run is reported as
     APPROXIMATE, with the positions where pruning happened);
  4. compares the result with the published candidate (verify_heldt_2318_317.py):
       - reachability: is every candidate letter allowed by the confusion model?
       - agreement: how many positions of the automatic result equal the candidate?
       - scores: model score of the automatic result vs. the candidate.

The automatic result is a proposal; the published candidate was fixed from the
contemporary margin decipherment and is NOT expected to equal the Viterbi optimum.
Exit status 0 = candidate reachable under the confusion model, 1 = not reachable.

Requirements: see requirements.txt (numpy, wordfreq).
Usage: python3 viterbi_heldt_2318_317.py [--source wordfreq|eltec|telegraph|mixed] [--mix-weight 10] [--order 3|4|5|6] [--beam 200000] [--penalty 3.0] [--illegible 1.0]
"""
import argparse
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ngram_model import SparseNgram, build  # noqa: E402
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


NEG = -1e18


def viterbi(opts, M):
    """Exact search. State = last (order-1) plaintext letters, held as a dense
    numpy array; positions before the first full context use lower contexts by
    marginalising over the missing letters (uniform start)."""
    order = M.ndim
    n = len(opts)
    cost = np.full((n, 26), NEG)
    for i, o in enumerate(opts):
        for p, (_, c) in o.items():
            cost[i, ord(p) - 97] = c
    # first order-1 letters: no conditional score, only costs (state built up)
    V = np.zeros((26,) * (order - 1))
    for j in range(order - 1):
        shape = [1] * (order - 1)
        shape[j] = 26
        V = V + cost[j].reshape(shape)
    back = []
    for i in range(order - 1, n):
        cand = V[..., None] + M + cost[i]              # (prev..., new)
        arg = cand.argmax(axis=0)                      # best oldest letter
        V = cand.max(axis=0)
        back.append(arg)
    flat = int(V.argmax())
    best = float(V.max())
    state = list(np.unravel_index(flat, V.shape))
    letters = list(state)
    for arg in reversed(back):
        old = int(arg[tuple(state)])
        state = [old] + state[:-1]
        letters.insert(0, old)
    return ''.join(chr(97 + x) for x in letters), best


def viterbi_sparse(opts, M, beam):
    """Viterbi over reachable states (strings of the last order-1 letters).
    Returns (plain, score, pruned_positions)."""
    n_ctx = M.order - 1
    states = {'': (0.0, None)}            # state -> (score, backpointer index)
    history = []                           # per position: list of (state, prev_state)
    pruned = []
    for i, o in enumerate(opts):
        nxt = {}
        for st, (sc, _) in states.items():
            for p, (_, cost) in o.items():
                v = sc + cost + (M.logp(st, p) if len(st) >= n_ctx else 0.0)
                ns = (st + p)[-n_ctx:]
                cur = nxt.get(ns)
                if cur is None or cur[0] < v:
                    nxt[ns] = (v, st)
        if len(nxt) > beam:
            pruned.append(i)
            nxt = dict(sorted(nxt.items(), key=lambda kv: -kv[1][0])[:beam])
        history.append({k: v[1] for k, v in nxt.items()})
        states = nxt
    st = max(states, key=lambda k: states[k][0])
    best = states[st][0]
    letters = []
    for i in range(len(opts) - 1, -1, -1):
        letters.append(st[-1])
        st = history[i][st]
    return ''.join(reversed(letters)), best, pruned


def path_score(plain, opts, M):
    sc = 0.0
    if isinstance(M, SparseNgram):
        for i, p in enumerate(plain):
            if p not in opts[i]:
                return None
            sc += opts[i][p][1]
            if i >= M.order - 1:
                sc += M.logp(plain[i - M.order + 1:i], p)
        return sc
    order = M.ndim
    for i, p in enumerate(plain):
        if p not in opts[i]:
            return None
        sc += opts[i][p][1]
        if i >= order - 1:
            sc += M[tuple(ord(c) - 97 for c in plain[i - order + 1:i + 1])]
    return sc


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--order', type=int, default=4, choices=(3, 4, 5, 6))
    ap.add_argument('--beam', type=int, default=200000)
    ap.add_argument('--source', default='wordfreq', choices=('wordfreq', 'eltec', 'telegraph', 'mixed'))
    ap.add_argument('--mix-weight', type=float, default=10.0)
    ap.add_argument('--penalty', type=float, default=3.0)
    ap.add_argument('--illegible', type=float, default=1.0)
    a = ap.parse_args()

    reading = READING.replace(' ', '')
    conf = confusions()
    opts = options(reading, conf, a.penalty, a.illegible)
    M = (build(a.order, source=a.source, mix_weight=a.mix_weight) if a.order <= 4
         else SparseNgram(a.order, source=a.source, mix_weight=a.mix_weight))

    if a.order <= 4:
        auto, auto_score = viterbi(opts, M)
        pruned = []
    else:
        auto, auto_score, pruned = viterbi_sparse(opts, M, a.beam)
    unreachable = [(i, reading[i], CANDIDATE[i]) for i in range(len(reading))
                   if CANDIDATE[i] not in opts[i]]
    cand_score = path_score(CANDIDATE, opts, M)
    agree = sum(x == y for x, y in zip(auto, CANDIDATE))

    print(f'model     : {a.source}' + (f' (weight {a.mix_weight})' if a.source == 'mixed' else '') + f', order {a.order}, penalty {a.penalty}, illegible {a.illegible}')
    print('search    : ' + ('EXACT' if not pruned else
          f'APPROXIMATE (beam {a.beam}; pruned at {len(pruned)} positions: groups '
          + ','.join(sorted({str(i // 4 + 1) for i in pruned}, key=int)) + ')'))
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
