#!/usr/bin/env python3
"""German letter n-gram models (orders 3 and 4) for the 1870 decryption scripts.

Text is lower-case a-z without spaces (ä->ae, ö->oe, ü->ue, ß->ss), as in the
telegrams. Counts come from wordfreq word frequencies plus word junctions
(dispatches have no word spaces). Probabilities are interpolated:

    P(d | a b c) = l4 P4(d|abc) + l3 P3(d|bc) + l2 P2(d|c) + l1 P1(d)

so unseen 4-grams never get probability zero. The result is a log-probability
array of shape (26,)*order: model[a, b, c, d] = log P(d | a b c).

Deterministic for a given wordfreq version; built in a few seconds.
"""
import numpy as np
from wordfreq import top_n_list, word_frequency

LAMBDAS = {4: (0.60, 0.25, 0.10, 0.05), 3: (0.75, 0.18, 0.07)}


def norm(w):
    w = w.lower().replace('ä', 'ae').replace('ö', 'oe').replace('ü', 'ue').replace('ß', 'ss')
    return ''.join(c for c in w if 'a' <= c <= 'z')


def _texts(n_words, n_junction):
    """(string, weight) pairs: words and junctions between frequent words"""
    top = [(norm(w), word_frequency(w, 'de')) for w in top_n_list('de', n_words)]
    top = [(w, f) for w, f in top if w]
    yield from top
    # junctions: one per running word, so their total mass equals the word mass
    head = top[:n_junction]
    s_all = sum(f for _, f in top)
    s_head = sum(f for _, f in head)
    for w1, f1 in head:
        for w2, f2 in head:
            yield w1[-3:] + w2[:3], f1 * f2 / s_head ** 2 * s_all


def build(order=4, n_words=100000, n_junction=400):
    if order not in (3, 4):
        raise ValueError('order must be 3 or 4')
    counts = [np.zeros((26,) * k) for k in range(1, order + 1)]
    for s, f in _texts(n_words, n_junction):
        idx = [ord(c) - 97 for c in s]
        for k in range(1, order + 1):
            C = counts[k - 1]
            for i in range(len(idx) - k + 1):
                C[tuple(idx[i:i + k])] += f
    # conditional probabilities P_k(last | previous k-1), add-epsilon smoothing
    probs = []
    for k, C in enumerate(counts, start=1):
        C = C + 1e-9
        probs.append(C / C.sum(axis=-1, keepdims=True))
    lam = LAMBDAS[order]
    shape = (26,) * order
    P = np.zeros(shape)
    for k in range(order, 0, -1):                 # broadcast lower orders up
        pk = probs[k - 1].reshape((1,) * (order - k) + (26,) * k)
        P = P + lam[order - k] * np.broadcast_to(pk, shape)
    return np.log(P)


def score(text, model):
    """log-probability of a lower-case a-z string under the model"""
    order = model.ndim
    idx = [ord(c) - 97 for c in text]
    return float(sum(model[tuple(idx[i - order + 1:i + 1])] for i in range(order - 1, len(idx))))


if __name__ == '__main__':
    m = build(4)
    for t in ('seefrontennochmalsschiessen', 'icefronsennochmaldsodietder'):
        print(f'{t:32s} {score(t, m) / (len(t) - 3):7.3f} per letter')
