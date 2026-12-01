# RM 1/2318, sn. 317 (fol. 157) – Heldtova depeša z 1. 8. 1870: obsahová rekonštrukcia

*1. 12. 2026. Dopĺňa `RM1-2318-telegrams-1870-sk.md` §11.1, kde zostali nevylúštené skupiny 21–27 a 30–31. Aritmetickú kontrolu robí `scripts/verify_heldt_2318_317.py`.*

**Stav:** obsahovo zrekonštruované s evidovanými emendáciami a nečitateľnými miestami. Voči obrazovému čítaniu (186 písmen, 16 nečitateľných) vyžaduje kandidát **18 náhrad čitateľných písmen a 16 doplnení**; skupiny 30–31 sú spätne vypočítané z okrajového textu. Doslovný kryptografický text má WEITR a JAEGERBERG; Jäger[s]berg je redakčné doplnenie.

## Kľúč k medzere
Okrajový dešifrát (atrament, kolmo cez šifrový text) som prečítal po otočení výrezu v plnom rozlíšení. Tretí riadok znie **„Seefronten nochmals schiessen“**, nie „Geschütze …“, ako som predtým predpokladal. Písmeno „n“ v slove „Seefronten“ je dopísané nad riadok.

## Overenie na šifrovom texte (ROMA, P = C + ROMA, fáza 0 v každej skupine)
| # | čítanie | potrebný šifrový text | otvorený text | emendácia |
|---|---|---|---|---|
| 21 | ?OSF | BQSF | seef | ? = B, O/Q |
| 22 | AA?S | AABT | ront | ? = B, S/T |
| 23 | NZBO | NZBO | enno | presne |
| 24 | LTAA | LTAA | chma | presne |
| 25 | U?GO | UEGC | lssc | ? = E, O/C |
| 26 | ?UST | QUSS | hies | ? = Q, T/S |
| 27 | ?Q?D | BQBB | senb | ? = B, D/B |
| 28–29 | NEOT FGBG | NEOT IGBG | esat zung | F/I (už v §11.1) |
| 30–31 | ???? ???? | NZJO UXGT | envo llst | zo skenu nečitateľné, rekonštruované podľa okraja |

- Skupiny 23 a 24 sedia presne, pri ostatných ide výlučne o zámeny známe už z depeší 4332 a L2 (A/O/Q/C, S/T, B/D/R).
- Pre skupiny 30–31 vychádza z rekonštrukcie šifrový text **NZJO UXGT**. Na skene je pod atramentom vidieť len slabé stopy; overiť na origináli.

## Úplný otvorený text
> **Seit meinem letzten Bericht über Armirung ist fleissig weit[e]r gearbeitet worden. Morgen werden Seefronten nochmals schiessen. Besatzungen vollständig. Bau einer neuen Redoute oberhalb Jäger[s]berg in Aussicht genommen. Heldt.**

Preklad: „Od mojej poslednej správy o vyzbrojovaní sa usilovne pracovalo ďalej. Zajtra budú námorné fronty [pevnostné batérie obrátené k moru] ešte raz strieľať. Posádky sú kompletné. Plánuje sa stavba novej reduty nad Jägersbergom. Heldt.“

- „Seefronten“ = batérie Friedrichsortu obrátené k moru. Ide pravdepodobne o skúšobnú streľbu po dokončení vyzbrojenia.
- Obsah depeše je tým známy celý. Pozorovaná konvencia znamienka (stanice P = C + K, Berlín P = C − K) platí aj tu.

## Poznámka k Viterbiho skriptu
Opravený skript (1. 12. 2026) má rozšírenú, symetrickú tabuľku zámen (vrátane S/T, O/C, D/B), presné hľadanie bez orezávania a tetragramový model (`scripts/ngram_model.py`, interpolovaný s nižšími rádmi). Kandidát je dosiahnuteľný (test `tests/test_reproduction.py`). Automatické optimum sa s kandidátom zhoduje v 160 zo 186 pozícií pri tetragramoch (158 pri trigramoch). Zvyšné rozdiely (napr. *derden iceflossen* namiesto *werden Seefronten*) ukazujú, že písmenový model sám text nenájde. Kandidát stojí na dobovom okrajovom dešifráte.

## Fragment fol. 8 RM 1/1887
Nie je nevyriešený: je to koniec depeše L3 z fol. 7 (… *auf die Spur gekommen. Vorsicht.*), pozri `numeric-open-groups-sk.md`.
