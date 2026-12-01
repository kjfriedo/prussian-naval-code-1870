# Domain corpus: German military texts of 1870/71

Training text for the `telegraph` letter models (`scripts/corpus_telegraph.py`).
Both books are in the public domain; the files are cleaned OCR text (Google Books /
user-supplied OCR), with OCR errors left in place. Only the normalised letter stream is
used by the models.

| file | source | letters (normalised) |
|---|---|---|
| `kriegsdepeschen_1870_71.txt` | v. Friedenthal (ed.), *Kriegs-Depeschen aus den Jahren 1870/71 aus rein amtlichen Quellen entnommen*, Berlin: Selbstverlag [1871?]; scan Bayerische Staatsbibliothek (Google Books id kVdUAAAAcAAJ). ~200 official war telegrams (Podbielski, Moltke, Wilhelm …) | see corpus_telegraph.py |
| `verdy_im_grossen_hauptquartier_1870_71.txt` | J. v. Verdy du Vernois, *Im Großen Hauptquartier 1870/71. Persönliche Erinnerungen*, 4th ed., Berlin: Mittler 1896 | see corpus_telegraph.py |

Cleaning: Google boilerplate and title-page noise removed, ſ→s, hyphenated line breaks
joined, lines with less than 60 % letters dropped (Verdy). Known OCR confusions such as
"Geschüße" for "Geschütze" are not corrected.

The decrypted 1870 naval dispatches themselves are deliberately **not** included, so that
the Heldt test (RM 1/2318/317) is not trained on its own text.
