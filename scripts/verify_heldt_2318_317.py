#!/usr/bin/env python3
"""Reproducible check of Heldt's dispatch BArch RM 1/2318/317 (Friedrichsort, 1 Aug 1870).

Three layers are kept apart:
  1. READING   - visual transcription of the cipher groups ('?' = illegible)
  2. MARGIN    - the contemporary ink decipherment in the margin (source text)
  3. CANDIDATE - the literal plaintext that fits the reading letter by letter
                 (ROMA, P = C + K, A = 0); its re-encryption is compared with the
                 reading and every difference is listed as a substitution of a
                 legible letter or a fill of an illegible position.

The CANDIDATE was not produced by viterbi_heldt_2318_317.py (that script is an
exploratory language-model search and does not reproduce it); it was fixed by
hand from the margin text. This script only verifies its arithmetic.
"""
K = [17, 14, 12, 0]  # ROMA

READING = ("BQWT VQWN NYZE CLHE WNSR ROVT DNSR JDUI UGBG REHF UQWS BUUW NUHR PQOR "
           "RQ?T N?RO APRN VAFG NZRE APRN ?OSF AA?S NZBO LTAA U?GO ?UST ?Q?D NEOT "
           "FGBG ???? ???? JOBD RSPA DQWH NDBE DQBR NPCA CQEB NDVA UNXA NSSR RQFG "
           "RZOU BEWC QFUE WAAM NZ")

MARGIN = ("Seit meinem letzten Bericht über Armirung ist fleissig weiter gearbeitet "
          "worden. Morgen werden Seefronten nochmals schiessen. Besatzungen "
          "vollständig. Bau einer neuen Redoute oberhalb Jägersberg in Aussicht "
          "genommen. Heldt.")

# literal cryptographic plaintext (note WEITR and JAEGERBERG as in the cipher)
CANDIDATE = ("seitmeinemletztenberichtuberarmirungistfleissigweitrgearbeitetworden"
             "morgenwerdenseefrontennochmalsschiessenbesatzungenvollstaendigbau"
             "einerneuenredouteoberhalbjaegerberginaussichtgenommen")


def enc(p):
    return ''.join(chr((ord(c) - 97 - K[i % 4]) % 26 + 65) for i, c in enumerate(p))


def main():
    rd = READING.replace(' ', '')
    ce = enc(CANDIDATE)
    print(f'reading: {len(rd)} letters ({rd.count("?")} illegible); candidate: {len(CANDIDATE)} letters')
    if len(rd) != len(CANDIDATE):
        raise SystemExit('LENGTH MISMATCH')
    subs, fills = [], []
    for i, (r, c) in enumerate(zip(rd, ce)):
        if r == '?':
            fills.append((i, c))
        elif r != c:
            subs.append((i, r, c))
    print(f'substitutions of legible letters: {len(subs)}; fills of illegible positions: {len(fills)}')
    print('pos group read->needed  plain')
    for i, r, c in subs:
        print(f'{i:3d} {i // 4 + 1:3d}   {r} -> {c}       {CANDIDATE[i]}')
    print('fills:', ' '.join(f'{i // 4 + 1}:{c}' for i, c in fills))
    groups = [ce[i:i + 4] for i in range(0, len(ce), 4)]
    print('candidate cipher:', ' '.join(groups))


if __name__ == '__main__':
    main()
