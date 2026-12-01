#!/usr/bin/env python3
"""German letter n-gram models for the 1870 decryption scripts.

  build(order)                    dense numpy model from wordfreq, orders 3 and 4
  build(order, source='eltec')    dense model from 19th-century novels (corpus_eltec.py)
  SparseNgram(order, source=...)  sparse model for any order 3..6 (5-gram, 6-gram),
                                  interpolated with all lower orders (Witten-Bell)

Sources: 'wordfreq' (modern word list + word junctions); 'eltec' (running text
of 21 German novels 1850-1895 in historical orthography, ~16.6 M letters);
'telegraph' (official war telegrams 1870/71 + Verdy du Vernois' staff memoir,
~0.56 M letters, corpus_telegraph.py); 'mixed' (eltec + telegraph x mix_weight).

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


def _text_counts(path, order, weight=1.0, counts=None):
    """n-gram counts of a normalised a-z text file (lines are separate texts),
    multiplied by weight and added to counts (if given)"""
    counts = counts or [dict() for _ in range(order + 1)]
    for line in open(path):
        a = np.frombuffer(line.strip().encode(), dtype=np.uint8).astype(np.int64) - 97
        for k in range(1, order + 1):
            if len(a) < k:
                continue
            code = np.zeros(len(a) - k + 1, dtype=np.int64)
            for j in range(k):
                code = code * 26 + a[j:len(a) - k + 1 + j]
            u, c = np.unique(code, return_counts=True)
            ck = counts[k]
            for x, n in zip(u.tolist(), c.tolist()):
                g = ''.join(chr(97 + (x // 26 ** (k - 1 - j)) % 26) for j in range(k))
                ck[g] = ck.get(g, 0.0) + n * weight
    return counts


def build(order=4, n_words=100000, n_junction=400, source='wordfreq', mix_weight=10.0):
    if order not in (3, 4):
        raise ValueError('order must be 3 or 4')
    if source != 'wordfreq':                      # same smoothing as SparseNgram
        sm = SparseNgram(order, source=source, mix_weight=mix_weight)
        M = np.zeros((26,) * order)
        for idx in np.ndindex(*(26,) * (order - 1)):
            h = ''.join(chr(97 + i) for i in idx)
            for d in range(26):
                M[idx + (d,)] = sm.prob(h, chr(97 + d))
        return np.log(M)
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


class SparseNgram:
    """Letter n-gram model stored as dictionaries of observed n-grams.

    Smoothing: interpolated Witten-Bell, recursively down to the unigram,

        P(d | h) = (c(h d) + T(h) * P(d | h')) / (c(h) + T(h))

    where h' is h without its oldest letter, c are weighted counts and T(h) the
    number of distinct letters seen after h. Every letter keeps a non-zero
    probability. logp() results are cached.
    """

    SCALE = 1e8   # word frequencies -> pseudo token counts (Witten-Bell needs counts)

    def __init__(self, order=6, n_words=100000, n_junction=400, source='wordfreq', mix_weight=10.0):
        if not 1 <= order <= 8:
            raise ValueError('order must be 1..8')
        self.order = order
        self.source = source
        if source in ('eltec', 'telegraph', 'mixed'):
            import os, sys
            sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
            import corpus_eltec
            import corpus_telegraph
            if source == 'eltec':
                self.counts = _text_counts(corpus_eltec.text_path(), order)
            elif source == 'telegraph':
                self.counts = _text_counts(corpus_telegraph.text_path(), order)
            else:   # ELTeC novels + military texts of 1870/71 weighted by mix_weight
                self.counts = _text_counts(corpus_eltec.text_path(), order)
                _text_counts(corpus_telegraph.text_path(), order, mix_weight, self.counts)
        elif source == 'wordfreq':
            self.counts = [dict() for _ in range(order + 1)]   # counts[k][str of length k]
            for s, f in _texts(n_words, n_junction):
                for k in range(1, order + 1):
                    ck = self.counts[k]
                    for i in range(len(s) - k + 1):
                        g = s[i:i + k]
                        ck[g] = ck.get(g, 0.0) + f * self.SCALE
        else:
            raise ValueError("source must be 'wordfreq', 'eltec', 'telegraph' or 'mixed'")
        # history statistics: total count and number of distinct followers
        self.hist = [dict() for _ in range(order)]           # hist[k][h] = (c(h), T(h))
        for k in range(1, order + 1):
            hk = self.hist[k - 1]
            for g, c in self.counts[k].items():
                h = g[:-1]
                tot, typ = hk.get(h, (0.0, 0))
                hk[h] = (tot + c, typ + 1)
        uni_total = sum(self.counts[1].values())
        self.uni = {chr(97 + i): (self.counts[1].get(chr(97 + i), 0.0) + 1e-9) / (uni_total + 26e-9)
                    for i in range(26)}
        self._cache = {}

    def prob(self, h, d):
        """P(d | h), h a string of length <= order-1"""
        key = (h, d)
        c = self._cache.get(key)
        if c is not None:
            return c
        if not h:
            p = self.uni[d]
        else:
            lower = self.prob(h[1:], d)
            st = self.hist[len(h)].get(h)
            if st is None:
                p = lower
            else:
                tot, typ = st
                p = (self.counts[len(h) + 1].get(h + d, 0.0) + typ * lower) / (tot + typ)
        self._cache[key] = p
        return p

    def logp(self, h, d):
        return float(np.log(self.prob(h[-(self.order - 1):] if self.order > 1 else '', d)))

    def score(self, text):
        return sum(self.logp(text[max(0, i - self.order + 1):i], text[i])
                   for i in range(self.order - 1, len(text)))


def score(text, model):
    """log-probability of a lower-case a-z string under the model"""
    order = model.ndim
    idx = [ord(c) - 97 for c in text]
    return float(sum(model[tuple(idx[i - order + 1:i + 1])] for i in range(order - 1, len(idx))))


if __name__ == '__main__':
    texts = ('seefrontennochmalsschiessen', 'icefronsennochmaldsodietder')
    for src in ('wordfreq', 'eltec'):
        m = build(4, source=src)
        for t in texts:
            print(f'{src:8s} dense  4 {t:30s} {score(t, m) / (len(t) - 3):7.3f} per letter')
        for order in (5, 6):
            sm = SparseNgram(order, source=src)
            for t in texts:
                print(f'{src:8s} sparse {order} {t:30s} {sm.score(t) / (len(t) - order + 1):7.3f} per letter')
