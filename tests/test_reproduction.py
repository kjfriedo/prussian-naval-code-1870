#!/usr/bin/env python3
"""Reproduction tests. Run from the repository root:  python3 tests/test_reproduction.py
(no pytest needed; numpy and wordfreq are required for the Viterbi test)."""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))

from letter_cipher import run                      # noqa: E402
from verify_heldt_2318_317 import CANDIDATE, READING, enc  # noqa: E402

PUBLISHED = ("seitmeinemletztenberichtuberarmirungistfleissigweitrgearbeitetworden"
             "morgenwerdenseefrontennochmalsschiessenbesatzungenvollstaendigbau"
             "einerneuenredouteoberhalbjaegerberginaussichtgenommen")


def test_candidate_is_published_text():
    assert CANDIDATE == PUBLISHED


def test_candidate_counts():
    rd = READING.replace(' ', '')
    ce = enc(CANDIDATE)
    assert len(rd) == len(ce) == 186
    fills = sum(r == '?' for r in rd)
    subs = sum(r != '?' and r != c for r, c in zip(rd, ce))
    assert (subs, fills) == (18, 16), (subs, fills)


def test_candidate_round_trip():
    ct = enc(CANDIDATE)
    groups = ' '.join(ct[i:i + 4] for i in range(0, len(ct), 4))
    assert run('ROMA', 1, groups).replace(' ', '') == CANDIDATE


def test_letter_cipher_grouping():
    # L1 (ROVER) must keep its 5-letter groups; regrouping by 4 breaks it
    assert run('ROVER', -1, 'tokmk rwilr ijzcn zzgkv') == 'capit ainha rveyw illge'
    assert run('ROVER', -1, 'tokmkrwilrijzcnzzgkv', continuous=True) == 'capitainharveywillge'
    assert run('ROVER', -1, 'tokm krwi lrij zcnz zgkv').replace(' ', '') != 'capitainharveywillge'


def test_ngram_model_normalised():
    import numpy as np
    from ngram_model import build, score
    for order in (3, 4):
        m = build(order)
        assert m.shape == (26,) * order
        assert np.allclose(np.exp(m).sum(axis=-1), 1.0)
    m4 = build(4)
    # German text must score better than the earlier automatic misreading
    assert score('seefrontennochmalsschiessen', m4) > score('icefronsennochmaldsodietder', m4)


def test_sparse_ngram_normalised():
    from ngram_model import SparseNgram
    for order in (5, 6):
        m = SparseNgram(order, n_words=5000, n_junction=50)
        for h in ('', 'sch', 'ertig', 'xqzjv'):
            h = h[-(order - 1):]
            total = sum(m.prob(h, chr(97 + i)) for i in range(26))
            assert abs(total - 1.0) < 1e-9, (order, h, total)


def test_eltec_corpus_if_cached():
    """runs only when the ELTeC corpus is already in the cache (needs git + network otherwise)"""
    from corpus_eltec import CACHE, COMMIT, YEARS
    path = os.path.join(CACHE, f'eltec-deu-{YEARS[0]}-{YEARS[1]}-{COMMIT[:8]}.txt')
    if not os.path.exists(path):
        print('  (skipped: run scripts/corpus_eltec.py once to download the corpus)')
        return
    assert sum(len(l) - 1 for l in open(path)) == 16586907
    from ngram_model import SparseNgram
    m = SparseNgram(5, source='eltec')
    assert m.score('seefrontennochmalsschiessen') > m.score('icefronsennochmaldsodietder')


def test_telegraph_corpus():
    from corpus_telegraph import text_path
    lens = [len(l) - 1 for l in open(text_path())]
    assert lens == [108201, 453385], lens


def test_viterbi_reaches_candidate():
    for order in ('3', '4'):
        r = subprocess.run([sys.executable, '-I', os.path.join(ROOT, 'scripts', 'viterbi_heldt_2318_317.py'),
                            '--order', order], capture_output=True, text=True)
        assert r.returncode == 0, r.stdout + r.stderr
        assert 'candidate reachable under the confusion model: OK' in r.stdout


if __name__ == '__main__':
    fails = 0
    for name, fn in sorted(globals().items()):
        if name.startswith('test_') and callable(fn):
            try:
                fn()
                print('PASS', name)
            except AssertionError as e:
                fails += 1
                print('FAIL', name, e)
    sys.exit(1 if fails else 0)
