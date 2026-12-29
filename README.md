# Prussian naval code and cipher, 1870

Reconstruction of the numeric code and the letter cipher used by the Prussian Navy in the Franco-Prussian War of 1870. The material comes from the telegrams of Vice-Admiral **Eduard von Jachmann** (North Sea station, Schillig/Wilhelmshaven), Rear-Admiral **Heldt** (Baltic, Kiel/Friedrichsort) and the Marine-Ministerium in Berlin.

Primary source: **Bundesarchiv RM 1/1887** „Chiffrirte Original-Depeschen“ (old registry mark XVII.1.5.12a). Related files are BArch RM 1/535, 1/2317, 1/2318, 1/529, 1/530, 1/551 and PA AA RZ 201/6206.

## 1. Numeric code (Jachmann → Berlin)

- **One-part code, broadly alphabetical** (highest number observed: 16105 *zwei*; 16428 *Meteor* in October). The total number of entries is not known. Group numbers grow with the alphabet: *ab-* ≈ 500, *D* ≈ 2700, *M* ≈ 7500–7950, *S* ≈ 11000, *Z* ≈ 15900–16100.
- **Low numbers (< ~300)** are grammatical and punctuation signs. Secure: 105 = linking *-s-* (A), 106 = *-schen* (B). Still grade C (aligned with T1, not independently confirmed): 25 end, 26 „,“, 154 „.“, 87/95 *-e*, 104 *-s-*.
- **Letters and syllables** are filed at the start of their letter section, before the full words: 3240 *e*, 3254 *en*, 419 *ak*, 434 *ar*, 8708/8709 *o*, 8732 *or*, 10640 *s*. This explains most apparent inversions found by `scripts/check_alphabetic_order.py`; the full-word inversion 7681 *Material* < 7828 *Marine* remains unexplained, so strict alphabetical order of all entries is not established (current v5 selection: 89 entries, 10 adjacent drops, 32 pairwise inversions, strict LIS 71).
- **Names are spelt by syllables:**
  - Oaksmith = 8708 419 10640 7516 5080 (o‑ak‑s‑mit‑h)
  - Harvey = 5079 434 13693 (h‑ar‑vey)
  - Torpedos = 12258 8732 9037 8733 (t‑or‑ped‑os)
  - Roerdansz = 9798 8717 9800 2681 8210 10640 15720
  - Bouvet = 810 162 (contemporary gloss for the pair; the split Bou‑/‑vet is hypothesis C)
- **October 1870 (RM 1/2318/601):** 810 162 = Bouvet, 13413 = und, 16428 = Meteor. None of these four numbers occurs in the August telegrams, so the identity of the October and August code books is likely (same sender, same format) but **not proven**; they are kept as a separate evidence set. 16428 lying beyond *zwei* (16105) suggests, but does not prove, a separate section for ship names.
- **Separable „zu“** (15923) stands before the infinitive: 15923 774 = *anzukaufen*.

### Evidence

| Telegram | Date | Groups | Plaintext source |
|---|---|---|---|
| T1 | filed 1 Aug, received 2 Aug, ad acta 4 Aug 1870 | 41 | Contemporary decipherment by Maj. v. Boehn, **RM 1/535 fol. 146** (FB 1190, registry XVII.1.1.15) – word-by-word alignment; meaning of 172 still open |
| T2 | 2 Aug 1870 | 34 | Decipherment on RM 1/1887 fol. 3 (FB 1246); copy in RM 1/535 fol. 186 (a copy of the same telegram, not an independent occurrence) |
| T3 | 2 Aug 1870 | 32 | Decipherment on RM 1/1887 fol. 4 (FB 1248) |
| T4 | 8 Aug 1870 | 37 | Decipherment on RM 1/1887 fol. 9–10 |
| RM 1/2318/601 | 16 Oct 1870 | – | Plain-text telegram with pencilled code groups (13413 und, 16428 Meteor, 810 162 Bouvet) |

All groups are listed in `data/groups-RM1-1887.tsv`. The code book, with confidence grades, is in `data/codebook-v5.tsv`.

**Confidence grades:**
- **A**: occurrences in two different telegrams (copies of one telegram do not count twice), consistent with the alphabet.
- **B**: one aligned occurrence.
- **C**: conjecture.
- **U**: unknown.

### Which code was it?

RM 1/2317 (fol. 318–320, 25–28 Jul 1870) shows the following:
- The War Ministry sent two copies of a **„Militair-Chiffre“**, one for Jachmann and one for Heldt.
- Jachmann returned his copy because he had already received a cipher from the **Auswärtiges Amt des Norddeutschen Bundes**.

New evidence from RM 1/551 (see `docs/RM1-551-880-Militaer-Chiffre-AA-sk.md`):
- On **21 Jul 1870** the Foreign Office (Thile) told the Marine-Ministerium that Jachmann did not yet have the **„Militär-Chiffre des Auswärtigen Amts“** and that a copy was being sent to him that day (RM 1/551/30).
- On **5 Aug 1870** Jachmann sent an enciphered telegram from Schillig directly to the Foreign Office. The Foreign Office's decipherment („Entzifferung“ No. 4, AA journal A 3657) was copied to the Navy (RM 1/551/130). It names Roerdansz, Dieudonné and Bouet.

Working hypothesis (strongly supported, not yet proven by a code exemplar): Jachmann's numeric code is the Foreign Office's **Militär-Chiffre**.

**Group 455 is the cipher designator.** PA AA RZ 201/6217 fol. 72 (A 3638, 5 Aug 1870) is the Foreign Office decipherment of a London telegram for Jachmann; it concerns a torpedo steamer, Captain Harvey and dynamite charges. The Foreign Office's draft forwarding it to Jachmann is marked „Tel. chiffr. Chf. 455“, dispatched 5 Aug, 6.30 p.m. The same designator appears on the 6 Aug reply to Jachmann's telegram No. 4 (RZ 201/6218 fol. 22, A 3657). That decipherment also shows two groups the Foreign Office could not read, marked with dots. T2, T3 and T4 all open with group 455, while T1 does not. So 455 names the code („Chiffre No. 455“) and is not a word of the text. This links Jachmann's numeric code directly to the Foreign Office cipher numbered 455. To test it, the following PA AA files should contain instructions on the North German Confederation ciphers from 1867 onwards:
- RAV 237/194 (St Petersburg, „Chiffre – Absendung und Verfahren“, 1859–1899)
- RAV 250/97 (Stockholm, „Chiffres“, VII 1867 –)
- RAV 85/9 (Genoa, „Chiffrierwesen“, 1867–1908)

## 2. Letter cipher (Berlin ↔ stations)

- Periodic additive cipher with A = 0. ROMA dispatches are written in **4-letter groups**, the ROVER dispatch L1 in **5-letter groups**. Decryption with the key phase restarting at each group works for both; for ROMA with 4-letter groups this is indistinguishable from a continuous key, so a restart per group is not proven. `letter_cipher.py` keeps the original grouping (or use `--continuous`).
- **Effective keys** (under the A = 0 convention; the original key words were not found): ROMA (end of Jul – Aug 1870) and ROVER (28 Sep 1870).
- **Observed sign convention** (correlates with the direction in all dispatches examined; no contemporary instruction found):
  - Berlin → station: `C = P + K`, so decrypt with `P = C − K`.
  - Station → Berlin: `C = P − K`, so decrypt with `P = C + K`. Observed in Jachmann's dispatch 4332 (RM 1/2318, sheets 37 + 41 + 39; filed 30 Jul, forwarded 31 Jul 1870, 2:20), Heldt's RM 1/2318/317 (1 Aug) and Heldt's dispatch L2 (6 Aug).
  - JMOA = −ROMA.
- **Handwriting confusions** met so far: I/J, I/S, C/E/O, A/U/Q/O, R/K/S/B, S/T, D/B, H/N, F/I.
- `scripts/viterbi_heldt_2318_317.py` searches over the documented confusion table with German letter models from `scripts/ngram_model.py`: orders 3–4 as dense numpy arrays (exact search), orders 5–6 as sparse Witten-Bell models (search over reachable states; reported as APPROXIMATE when the 8 consecutive illegible letters of groups 30–31 exceed the beam). Two training sources (`--source`):
  - `wordfreq` – modern German word list with word junctions;
  - `eltec` – running text of **21 German novels 1850–1895 in historical orthography** (~16.6 million letters) from ELTeC-deu, selected and normalised reproducibly by `scripts/corpus_eltec.py` (downloaded on first use, pinned commit; not stored in this repository).

  - `telegraph` – military German of 1870/71: v. Friedenthal, *Kriegs-Depeschen aus den Jahren 1870/71* (~200 official war telegrams) and Verdy du Vernois, *Im Großen Hauptquartier 1870/71* (1896); ~0.56 million letters, cleaned OCR in `data/corpus/` (public domain);
  - `mixed` – `eltec` plus `telegraph` weighted by `--mix-weight`.

  The decrypted naval dispatches themselves are not used for training.

  Agreement of the automatic optimum with the published candidate (of 186 letters; best penalty per cell):

  | source | order 3 | order 4 | order 5 | order 6 |
  |---|---|---|---|---|
  | wordfreq | 158 | 160 | 160 | 142 |
  | eltec (novels 1850–1895) | | 160 | **166** | 163 |
  | telegraph (war telegrams + memoir 1870/71) | | 159 | **166** | |
  | mixed (eltec + telegraph ×10 / ×30) | | 160 | 165 / 166 | 161 / 163 |

  Period text helps (the 5-gram models recover *fleissig*, *gearbeitet worden*, *Redoute*, *oberhalb Jägerberg*), but all 19th-century sources level off at 166/186. The centre of the dispatch is never recovered (best: *derden desfrossen nochmala sowie fuer desatzung*, for *werden Seefronten nochmals schiessen Besatzungen*): at this density of doubtful letters a letter model cannot decide between readings, and the candidate rests on the contemporary margin decipherment. `scripts/verify_heldt_2318_317.py` separates reading, margin text and candidate and lists every emendation.

```
python3 scripts/letter_cipher.py ROMA + "KUKI LTSR"   # -> biwi cher
# Heldt, 6 Aug 1870: reading the 3rd letter K as B (K/B confusion) gives "bini cher" = "Bin ich er[mächtigt] …"
```

Example – Heldt, RM 1/2318/317 (Friedrichsort, 1 Aug 1870), ROMA, `P = C + K`. **Content reconstructed** from the contemporary margin decipherment and the cipher, with recorded emendations: against the visual reading (186 letters, 16 illegible) the candidate needs 18 substitutions of legible letters and 16 fills; groups 30–31 (NZJO UXGT) are back-computed. Literal cipher text has WEITR and JAEGERBERG.
> Seit meinem letzten Bericht über Armirung ist fleissig weit[e]r gearbeitet worden. Morgen werden Seefronten nochmals schiessen. Besatzungen vollständig. Bau einer neuen Redoute oberhalb Jäger[s]berg in Aussicht genommen. Heldt.

Readings and emendations group by group are in `docs/RM1-2318-317-full-decryption-sk.md`.

## Repository layout

```
data/codebook-v5.tsv          reconstructed code book (group, value, grade, evidence …)
data/groups-RM1-1887.tsv      transcription of all numeric groups (telegram, folio, image, position)
docs/                         research notes (Slovak) on RM 1/2317 and RM 1/2318
scripts/letter_cipher.py      ROMA/ROVER encryption/decryption
scripts/check_alphabetic_order.py   one-part-code check: adjacent drops, all pairwise inversions, LIS
scripts/verify_heldt_2318_317.py    arithmetic check of the Heldt 2318/317 candidate
requirements.txt                    versions for the Viterbi script (numpy, wordfreq)
scripts/ngram_model.py              German letter models: dense 3-/4-gram, sparse 5-/6-gram (Witten-Bell)
scripts/corpus_eltec.py             19th-century training corpus (ELTeC-deu, 1850-1895, CC BY 4.0)
scripts/corpus_telegraph.py         1870/71 military corpus (data/corpus/, public domain)
scripts/viterbi_heldt_2318_317.py   Viterbi search (order 3-6) + reachability/agreement check
tests/test_reproduction.py          reproduction tests (python3 tests/test_reproduction.py)
```

## Open questions

- Decipherments of T3/T4 outside RM 1/1887 have not been found.
- RM 1/2318/317, groups 30–31 are illegible on the scan; reconstructed as NZJO UXGT ("envo llst"), to be checked on the original.
- RM 1/1887 fol. 8 ("mszv ffei tvf") is the end of the Berlin dispatch on fol. 7 (ROMA, `P = C − K`): "… auf die Spur gekommen. Vorsicht." (first letter read m, emended d). All letter dispatches found so far are therefore fully decrypted.
- Numeric groups still without a secure meaning: 11, 41, 84, 89, 130, 172, 249, 2347, 2426, 9295, 10789, 13158, 14450 (see `docs/numeric-open-groups-sk.md`).
- The ciphertext of the 25 Jul 1870 telegram to Bismarck (PA AA RZ 201/6206, fol. 83–84, decipherment only) has not been found in the files checked so far.
- The following files are not digitised and still need to be consulted: RM 1/2863, RM 31/637–638, RM 31/652 („Segelordres, Chiffre, Codex, Signalwesen“, 1875–1879) and the PA AA RAV files listed above.

## Sources

Images are not included in this repository. They can be viewed in the Bundesarchiv portal *invenio* (BArch RM 1/…) and in PA AA *invenio*. Cite as **BArch RM 1/1887** and so on.

Author: Jozef Krajčovič (kjfriedo).

## Third-party data

The `eltec` letter model is trained on ELTeC-deu (COST Action CA16204 *Distant Reading for European Literary History*), https://github.com/COST-ELTeC/ELTeC-deu, licensed CC BY 4.0. The corpus is downloaded by the script and is not redistributed here.

## License

Everything in this repository – code, data and documentation – is licensed under
[CC BY-NC 4.0](LICENSE) (attribution required, no commercial use without permission).
Copyright, attribution and permission details: [NOTICE](NOTICE).
