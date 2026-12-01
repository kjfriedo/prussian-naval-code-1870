# Prussian naval code and cipher, 1870

Reconstruction of the numeric code and the letter cipher used by the Prussian Navy in the Franco-Prussian War of 1870. The material comes from the telegrams of Vice-Admiral **Eduard von Jachmann** (North Sea station, Schillig/Wilhelmshaven), Rear-Admiral **Heldt** (Baltic, Kiel/Friedrichsort) and the Marine-Ministerium in Berlin.

Primary source: **Bundesarchiv RM 1/1887** „Chiffrirte Original-Depeschen“ (old registry mark XVII.1.5.12a). Related files are BArch RM 1/535, 1/2317, 1/2318, 1/529, 1/530, 1/551 and PA AA RZ 201/6206.

## 1. Numeric code (Jachmann → Berlin)

- **One-part alphabetical code** with roughly 16,100 entries. Group numbers grow with the alphabet: *ab-* ≈ 500, *D* ≈ 2700, *M* ≈ 7500–7950, *S* ≈ 11000, *Z* ≈ 15900–16100.
- **Low numbers (< ~300)** are grammar and punctuation: 25 = end, 26 = „,“, 154 = „.“, 95/87 = -e, 104/105 = -s- (linking *s*), 106 = -schen.
- **Letters and syllables** are filed at the start of their letter section, before the full words: 3240 *e*, 3254 *en*, 419 *ak*, 434 *ar*, 8708/8709 *o*, 8732 *or*, 10640 *s*. This explains most apparent inversions in `scripts/check_alphabetic_order.py`.
- **Names are spelt by syllables:**
  - Oaksmith = 8708 419 10640 7516 5080 (o‑ak‑s‑mit‑h)
  - Harvey = 5079 434 13693 (h‑ar‑vey)
  - Torpedos = 12258 8732 9037 8733 (t‑or‑ped‑os)
  - Roerdansz = 9798 8717 9800 2681 8210 10640 15720
  - Bouvet = 810 162
- **Ship names** come after the end of the alphabet: 16428 = Meteor.
- **Separable „zu“** (15923) stands before the infinitive: 15923 774 = *anzukaufen*.

### Evidence

| Telegram | Date | Groups | Plaintext source |
|---|---|---|---|
| T1 | 1 Aug 1870 | 41 | Contemporary decipherment by Maj. v. Boehn, **RM 1/535 fol. 146** (FB 1190) – full word-by-word alignment |
| T2 | 2 Aug 1870 | 34 | Decipherment on RM 1/1887 fol. 3 (FB 1246); copy in RM 1/535 fol. 186 |
| T3 | 2 Aug 1870 | 32 | Decipherment on RM 1/1887 fol. 4 (FB 1248) |
| T4 | 8 Aug 1870 | 37 | Decipherment on RM 1/1887 fol. 9–10 |
| RM 1/2318/601 | 16 Oct 1870 | – | Plain-text telegram with pencilled code groups (13413 und, 16428 Meteor, 810 162 Bouvet) |

All groups are listed in `data/groups-RM1-1887.tsv`. The code book, with confidence grades, is in `data/codebook-v5.tsv`.

**Confidence grades:**
- **A**: two independent occurrences, consistent with the alphabet.
- **B**: one aligned occurrence.
- **C**: conjecture.
- **U**: unknown.

### Which code was it?

RM 1/2317 (fol. 318–320, 25–28 Jul 1870) shows the following:
- The War Ministry sent two copies of a **„Militair-Chiffre“**, one for Jachmann and one for Heldt.
- Jachmann returned his copy because he had already received a cipher from the **Auswärtiges Amt des Norddeutschen Bundes**.

Working hypothesis (not yet proven): Jachmann's numeric code is the **Foreign Office code**. To test it, the following PA AA files should contain instructions on the North German Confederation ciphers from 1867 onwards:
- RAV 237/194 (St Petersburg, „Chiffre – Absendung und Verfahren“, 1859–1899)
- RAV 250/97 (Stockholm, „Chiffres“, VII 1867 –)
- RAV 85/9 (Genoa, „Chiffrierwesen“, 1867–1908)

## 2. Letter cipher (Berlin ↔ stations)

- Periodic additive cipher with A = 0. Text is sent in **4-letter groups**, and the key phase restarts at 0 in every group.
- **Keys:** ROMA (Jul/Aug 1870) and ROVER (28 Sep 1870).
- **Direction rule:**
  - Berlin → station: `C = P + K`, so decrypt with `P = C − K`.
  - Station → Berlin: `C = P − K`, so decrypt with `P = C + K`. This was verified on Jachmann's dispatch 4332 (30 Jul), Heldt's RM 1/2318/317 (1 Aug) and Heldt's dispatch of 6 Aug.
  - JMOA = −ROMA.
- **Handwriting confusions** to allow for: I/J, I/S, C/E, A/U/Q/O, R/K/S/B, H/N. `scripts/viterbi_heldt_2318_317.py` resolves them with a German trigram model.

```
python3 scripts/letter_cipher.py ROMA + "KUKI LTSR"   # -> biwi cher
# Heldt, 6 Aug 1870: reading the 3rd letter K as B (K/B confusion) gives "bini cher" = "Bin ich er[mächtigt] …"
```

Example – Heldt, RM 1/2318/317 (Friedrichsort, 1 Aug 1870), **fully decrypted** with ROMA, `P = C + K`:
> Seit meinem letzten Bericht über Armirung ist fleissig weit[e]r gearbeitet worden. Morgen werden Seefronten nochmals schiessen. Besatzungen vollständig. Bau einer neuen Redoute oberhalb Jägersberg in Aussicht genommen. Heldt.

Readings and emendations group by group are in `docs/RM1-2318-317-full-decryption-sk.md`.

## Repository layout

```
data/codebook-v5.tsv          reconstructed code book (group, value, grade, evidence …)
data/groups-RM1-1887.tsv      transcription of all numeric groups (telegram, folio, image, position)
docs/                         research notes (Slovak) on RM 1/2317 and RM 1/2318
scripts/letter_cipher.py      ROMA/ROVER encryption/decryption
scripts/check_alphabetic_order.py   one-part-code consistency check
scripts/viterbi_heldt_2318_317.py   Viterbi decoder for doubtful letter readings
```

## Open questions

- Decipherments of T3/T4 outside RM 1/1887 have not been found.
- RM 1/2318/317, groups 30–31 are illegible on the scan; reconstructed as NZJO UXGT ("envo llst"), to be checked on the original.
- RM 1/1887 fol. 8 ("mszv ffei tvf") is the end of the Berlin dispatch on fol. 7 (ROMA, `P = C − K`): "… auf die Spur gekommen. Vorsicht." (first letter read m, emended d). All letter dispatches found so far are therefore fully decrypted.
- Numeric groups still without a secure meaning: 11, 41, 84, 89, 130, 172, 249, 455, 2347, 2426, 9295, 10789, 13158, 14450 (see `docs/numeric-open-groups-sk.md`).
- The ciphertext of the 25 Jul 1870 telegram to Bismarck (PA AA RZ 201/6206, fol. 83–84) is not preserved.
- The following files are not digitised and still need to be consulted: RM 1/2863, RM 31/637–638, RM 31/652 („Segelordres, Chiffre, Codex, Signalwesen“, 1875–1879) and the PA AA RAV files listed above.

## Sources

Images are not included in this repository. They can be viewed in the Bundesarchiv portal *invenio* (BArch RM 1/…) and in PA AA *invenio*. Cite as **BArch RM 1/1887** and so on.

Author: Jozef Krajčovič (kjfriedo).

## License

Everything in this repository – code, data and documentation – is licensed under
[CC BY-NC 4.0](LICENSE) (attribution required, no commercial use without permission).
Copyright, attribution and permission details: [NOTICE](NOTICE).
