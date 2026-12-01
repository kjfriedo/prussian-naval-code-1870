# RM 1/2318, 1/530, 1/551: šifrové telegramy 1870 a heslo ROMA

*Claude, 23. 11. 2026. Zdroj: plné snímky z Drive (RM 1/2318: 982, RM 1/530: 523, RM 1/551: 540). Všetky snímky s telegrafickými formulármi (2318: 225, 530: 59, 551: 78) som prezrel v náhľadoch so zvýšeným kontrastom a podozrivé zväčšil.*

## 1. Prehľad šifrových telegramov
| spis / snímka | čo to je | stav |
|---|---|---|
| 2318/37, 41, 39 | **jeden** písmenový telegram, Schillig → Ober-Commando der Marine, podané 30. 7. (pole dátumu „W. 30/7“, čítanie 30/31 nie je úplne isté), expedované 31. 7. 1870 o 2:20, Nr 47–49/100, J.-Nr. **4332**, „27 Gruppen“, podpis Jachmann | **vylúštený** (§2) |
| 2318/601 (fol. 298) | Jachmann, Schillig 16. 10. 1870, otvorený text so štyrmi **číselnými skupinami** `810 162 13413 16428`, ceruzkou dobový rozklad | čítanie (§3) |
| 551/121 (fol. 60) | „Entzifferung“ Jachmannovho telegramu Bismarckovi, Wilhelmshaven 25. 7. 1870, FB 943 | iba dešifrát, šifrovaný text v spise nie je |
| ostatné | 530: bez šifrových telegramov (len otvorené, tlačené pásky); 551: bez šifrových telegramov okrem 121 | — |

Upozornenie k auditu Gemini/v2: snímky 2318/39 a 41 nie sú samostatné depeše (39 „Jachmann, 22 písmen“, 41 „z Emdenu“). Spolu so snímkou 37 tvoria jednu depešu: formuláre majú poradové čísla 47, 48 a 49 zo 100, všetky tri nesú rovnaké denníkové číslo 4332 a v hlavičke snímky 37 stojí „27 Gruppen“. 9 + 12 + 6 skupín = 27 skupín, 106 písmen (posledná skupina má 2 písmená). Fáza kľúča plynule pokračuje cez všetky tri listy (36 a 84 sú deliteľné 4).

## 2. Depeša 4332 (Jachmann, 30./31. 7. 1870), heslo ROMA
Prepis (vizuálny základ; pre snímku 41 je to vizuálny základ z v2):
```
37: IGTM RFHH NUZU WSIE KQFA AYWN RGGL [H→I]EGE OMVR
41: FMGS NDOU BFCN WQIZ FQWF NXVA OFCB BOVH NGHA KQBD RZGE NWCM
39: VQHA PGIB NDGT IDYE AZIB NK
```
Dešifrovanie: **P = C + ROMA** (A=0, mod 26). Je to totožné s P = C − JMOA a zodpovedá Heldtovej L2.

Doslovný výsledok bez úprav:
`zufmittheilungueberarminiuslyssefahrwasseraustonneuzweifelhaftobschheutabendinseekommetaguuberstzrkernubey`

Po opravách glyfov:
`aufmittheilungueberarminiuslassefahrwasseraustonnenzweifelhaftobichheutabendinseekommetagueberstarkernebel`

> **Auf Mittheilung über Arminius lasse Fahrwasser austonnen. Zweifelhaft, ob ich heut Abend in See komme. Tag über starker Nebel.**
> (Na základe správy o Arminiovi dávam vytýčiť plavebnú dráhu bójami. Je neisté, či dnes večer vyplávam. Cez deň hustá hmla.)

Opravy (8 zo 106 znakov), každá je paleograficky prirodzená:
| poloha | napísané | treba | poznámka |
|---|---|---|---|
| 37:1 | I | J | v tomto rukopise I = J (jeden glyf) |
| 37:29 | H prečiarknuté, nad ním I | J | dobová oprava na „I“ = J, nie H; potvrdzuje, že pisár I/J nerozlišoval |
| 41:15 | I | B | emendácia v2, teraz podporená súvislým textom („ne**n**z**w**eifelhaft“ → *tonnen. Zweifelhaft*) |
| 41:29 | B | R | emendácia v2 (*ob ich*) |
| 39:7, 39:19 | I | S | glyf I/S; *Tag **ü**ber*, *N**e**bel* |
| 39:13 | I | J | I = J; *st**a**rker* |
| 39:22 | K | X | posledný znak; *Nebe**l*** |

Obsahová kontrola: telegram obsahovo nadväzuje na otvorenú depešu 2318/55 z 31. 7. (Arminius, hustá hmla). Obe však posiela Jachmann, takže tvrdenie, že 4332 je na ňu priamou odpoveďou, nie je preukázané; treba nájsť medziľahlú prichádzajúcu správu alebo porovnať presné časy podania.

Snímku 39 som teda nedešifroval hrubou silou ako samostatný 22-písmenový text (to zlyhalo, pozri `RM1-1887-posudenie-auditov-Claude.md` §3). Je to koniec tejto depeše s fázou kľúča 84 mod 4 = 0.

## 3. Smer použitia hesla ROMA
| depeša | odosielateľ → adresát | dešifrovanie |
|---|---|---|
| L3 (RM 1/1887, fol. 7–8) | Ministerium Berlin → Jachmann | P = C − ROMA |
| L2 (RM 1/1887, fol. 5–6) | Heldt, Friedrichsort → Berlin | P = C + ROMA |
| 4332 (RM 1/2318, 37/41/39) | Jachmann, Schillig → Berlin | P = C + ROMA |
| L1 (RM 1/1887, fol. 1) | Berlin → Jachmann | P = C − ROVER |

Pozorovaná konvencia (bez dobového návodu): Berlín C = P + K, stanice (Jachmann, Heldt) C = P − K. ROMA a ROVER sú efektívne kľúče pri A = 0, nie nájdené pôvodné heslá. Ide buď o obrátené čítanie Vigenèrovej tabuľky na staniciach, alebo o zámernú dvojsmernú konvenciu. Heslo ROMA platilo najmenej 30. 7.–6. 8. 1870. ROVER je doložené 28. 9. 1870 (L1), teda išlo o neskoršiu výmenu hesla.

## 4. Číselný kód: nový doklad z 16. 10. 1870 (2318/601)
Otvorený telegram Jachmanna (Schillig 143 SS 22) obsahuje uprostred číselné skupiny:
`bitte um mittheilung wo 810 162 13413 16428 sich befinden …`
Pod páskou je ceruzkou zapísaný dobový rozklad so šípkami:
- **810 162 = „Bouvet“** (francúzske avízo; dve skupiny, presné rozdelenie neuvedené)
- **13413 = „und“**
- **16428 = „Meteor“** (pruské delové člny Meteor a francúzsky Bouvet: súboj pri Havane 9. 11. 1870; v októbri bola ich poloha predmetom otázky)

Dôsledky pre kódovú knihu (vedené ako samostatný októbrový súbor dokladov; žiadne zo štyroch čísel sa v augustových telegramoch nevyskytuje, totožnosť knihy je pravdepodobná, nie dokázaná):
- **13413 = und** (stupeň B, dobový dešifrát). Hypotéza **13158 = und** (C) je tým **oslabená**, nie vyvrátená: vyvrátenie by vyžadovalo dokázať spoločnú knihu a to, že jedno slovo má jedinú hodnotu. 13158 leží medzi *um* (13008) a *und* (13413), takže v bloku 14450 13158 249 („24“) je skôr „un-“, slabika alebo iný prvok.
- **16428 = Meteor** leží za *zwei* (16105), teda **za koncom abecedy**. Naznačuje to (nedokazuje) osobitnú sekciu mien lodí na konci knihy. [Zastarané: 15327 a 15103 sú podľa zarovnania T1 *wolle(n)* a *wird*, nie mená lodí.] Pôvodne tu stálo: rovnako tak možno chápať 15327, 15103, 15720 a podobné vysoké čísla.
- **810 (+162) = Bou-vet:** 810 leží v pásme A/B. Potvrdzuje to, že mená sa skladajú zo slabikových alebo písmenových prvkov ako *Oaksmith* a *Roerdansz*. 162 patrí do nízkej gramatickej/slabikovej sekcie.
- Ten istý kód teda používal Jachmann aj v októbri 1870, nielen v auguste.

## 5. Ďalšie kroky
1. Zapísať 13413, 16428 a 810/162 do kódovej knihy v2 a znížiť 13158 z „und“ na U.
2. Testovať pravidlo smeru (§3) na ďalších depešiach, ak sa nájdu (RM 1/1617, RM 1/552 Bd. 2, 10/1870–).
3. Snímka 551/121: zistiť, či sa šifrovaný originál Jachmannovej depeše Bismarckovi z 25. 7. (FB 943) zachoval v AA (R 901?). Je to hotový pár šifra–dešifrát.

## 6. Hľadanie šifrovaného originálu depeše z 25. 7. 1870 v PA AA (23. 11. 2026)
- **PA AA RZ 201/6206** = „Akten betreffend den Krieg mit Frankreich 1870–1871“, Bd. 10, 25. 7. 1870 (I.A.B.c Frankreich 70), digitalizát id `a7dfa3db-16eb-41da-8595-addeab09de53`.
- Register (sn. 9): „Telegr. aus Wilhelmshaven v. 25/7. Von Dover keine Meldung über französ. Schiffe eingegangen (Abschrift an Gen. v. Moltke u. Marine-Min.)“, **A 3118, fol. 83–84**.
- **Fol. 83 (sn. 139) a fol. 84 (sn. 140):** dva exempláre formulára „Telegramm – **Entzifferung**“, Wilhelmshaven 25. 7. 1870, podané 3:13, prijaté 4:20 popoludní, „Der Vice-Admiral an Graf Bismarck“:
  > *Von Dover geht keine Meldung über französische Schiffe ein; nach den dänischen Küsten viel französische Schiffe gesehen sein sollen. (gez.) Jachmann.*
  - Fol. 84: odpis „an Gen. Gf. Moltke und Marine-Minist., Berlin 25. Juli 70“, ďalej „an Bernstorff London № 68“ a „J.-No. 1624“.
- **Šifrovaný text v spise nie je.** AA zakladalo do vecného spisu iba dešifrát z Chiffrir-Bureau, rovnako ako ministerstvo námorníctva (RM 1/551, sn. 121). Pásky s číslami zostávali v Chiffrir-Bureau a podľa doterajších nálezov sa nezachovali.
- Prehliadnuté aj: RZ 201/6346 (Geheime Akten Bd. 1, 17.–31. 7.), register sn. 3–5. Záznam o tejto depeši tam nie je.
- **Záver:** pár šifra–dešifrát pre 25. 7. sa v AA nezachoval. Ďalšia možnosť sú spisy Chiffrir-Bureau AA (ak existujú, napr. R 901 alebo RZ 607). Pravdepodobnejší zdroj je však sama Marine: Wilhelmshaven, odosielacie koncepty Jachmannovho štábu (BArch RM 31 Marinestation der Nordsee alebo RM 33 a podobné fondy, ak obsahujú rok 1870).

## 7. Fondy námorných útvarov 1870: kde by mohli byť koncepty (23. 11. 2026)
Prešiel som on-line inventáre Bundesarchivu (EAD, open-data): RM 1, 2, 3, 4, 5, 8, 31, 32, 33, 34, 38, 92 a pozostalosti N 226 (Batsch) a N 1062.
- **RM 33 Marinestation der Nordsee:** najstaršie spisy sú z roku 1873. Z roku 1870 sa nezachovalo nič, takže koncepty Jachmannovho štábu z Wilhelmshavenu tu nie sú.
- **RM 31 Marinestation der Ostsee:** z roku 1870 sú len RM 31/637–638 „Kriegsbereitschaft“ Bd. 1–2 a RM 31/633 „Freiwillige Seewehr“ (Kommandantur Kiel). Bez digitalizátu. Ako jediné by mohli obsahovať Heldtove koncepty L2 (Friedrichsort, 6. 8.), teda kontrolu smeru šifrovania na strane stanice.
- **RM 92 (lodné denníky):** pre rok 1870 iba denníky (Logbuch), žiadne telegramy. Denník vlajkovej lode Jachmanna z leta 1870 v zozname nie je.
- **RM 1/2863** „Nachlaß Adm. v. Stosch, Handakten Chef des Stabes K.Adm. Batsch 1870“, obsahuje aj „Korrespondenz mit Vizeadm. Jachmann“. Bez digitalizátu. Je to najlepší kandidát na súkromné alebo štábne kópie a koncepty.
- **RM 1/2317** „Kriegsbereitschaft der Marine anno 1870“ Bd. 1 (júl 1870): bez digitalizátu. Je to predchodca RM 1/2318. Depeša 4332 (podaná 30. 7., expedovaná 31. 7.) má poradové čísla 47–49 zo 100, takže ďalšie písmenové depeše z júla 1870 sú pravdepodobne v Bd. 1.
- **RM 1/552** „Nachrichten über … französische Flotte“ Bd. 2 (10/1870–1874): má digitalizát, zatiaľ neprezretý (pokračovanie RM 1/551).
- **N 226 Batsch:** obsahuje len listy z rokov 1871–1873.
- **GStA PK, VI. HA, Nl Jachmann, E. v.:** 7 VE, 1846–1884, findbuch nie je on-line. Možný zdroj súkromných kópií.

**Priority:**
1. RM 1/552 (digitalizát, prezrieť hneď).
2. Objednať digitalizáciu alebo nahliadnutie: RM 1/2317, RM 1/2863, RM 31/637–638.
3. Opýtať sa GStA PK na obsah Nl Jachmann.

## 8. RM 1/552 (Bd. 2, 10/1870–6/1874) — prehliadka (23. 11. 2026)
- Digitalizát id `91f28c1a-d1d3-4dc3-9656-6ff248707856`, 263 snímok. Starý obal: „Nachrichten über die Stärke, Bewegung … der französischen Flotte …“, Cap. XVII Tit. 1 Sect. 5 No. 9, Vol. 2. Prezrel som všetky snímky v náhľade a všetky telegrafné pásky (asi 20) pri plnom rozlíšení.
- **Šifrové telegramy ani číselné skupiny som nenašiel.** Pásky sú otvorené (napr. Jachmann, Schillig, 12. 10.: „französisches Geschwader vor Helgoland, Elisabeth hier“; Schillig, 24. 10.: „nordamerikanische Corvette Plymouth in Cuxhaven…“; Schillig, 4. 11.: „zuverlässige Meldung über französische Flotte am 3. November…“; Altona, 21. 4. 1871, Arendt). Ručne písané formuláre „Telegramm“ sú odpisy a koncepty v otvorenom texte (Cuxhaven, Kiel, konzuláty).
- Od jesene 1870 sa správy o pohybe francúzskeho loďstva posielali otvorene. Šifrovalo sa najmä v prvých týždňoch vojny (júl – august).
- Na páskach z októbra 1870 až apríla 1871 je registratúrna značka **„XVII 1.5.13“**. V on-line inventári RM 1 (EAD) sa nevyskytuje. Ide o ďalší, dnes nedohľadateľný zväzok tej istej série (popri XVII.1.5.12a = RM 1/1887).

## 9. „XVII 1.5.13“ dohľadané (23. 11. 2026)
- **XVII.1.5.13 nie je samostatný stratený zväzok.** Je to **pôvodné číslo dnešných RM 1/551–552**.
  - Obal RM 1/551 (sn. 2): „vom Juli 1870 bis Septbr. 1870, Cap. XVII Tit. 1 Sect. 5 No. ~~13~~ 9, Vol. 1, Cont. Vol. 2“. „13“ je prečiarknuté a nahradené „9“.
  - Obal RM 1/552 (sn. 2): „No. 13. 9.“, Vol. 2.
  - Pečiatky „XVII 1.5.13“ na telegramoch z októbra 1870 až apríla 1871 teda patria k pôvodnému číslu toho istého spisu. Inventár EAD uvádza iba nové číslo XVII.1.5.9. Preto som „13“ v ňom nenašiel.
- **Dôsledok pre stopu „XVII 1.1.5 Vol. 2 sub 1190“ (dešifrát T1):**
  - Registratúra v rokoch 1870/71 prečíslovávala. Staré čísla zostali na dokumentoch, nové sú na obaloch a v inventári.
  - Spis „XVII 1.1.5 Vol. 2“ z roku 1870 teda môže existovať pod iným dnešným číslom XVII.1.1.x. Podľa inventára to nemusí byť RM 1/860 (XVII.1.1.5, lekári 1863–1866).
  - Kontrola obalov:
    - RM 1/530 = „XVII 1. 1. 13a, Vol. 2, Cont. Vol. 3“, bez prečíslovania. Register na sn. 4 má „Acta XVII 1. 1. 13a“.
    - RM 1/2318 = obal „Ober-Commando der Marine“, „Cap. XVII Tit. 1 Sect. 1 No. 14(?), Vol. II, Cont. Vol. III“. Číslica za „1“ je pretiahnutá a môže ísť o opravu. Dokumenty vo vnútri majú pečiatku „XVII 1.1.10“.
  - RM 1/2318 pochádza z registratúry **Ober-Commando der Marine**, nie Marine-Ministeria. Ober-Commando malo vlastnú radu XVII.1.1.x (napr. 1.1.10). „XVII 1.1.5 Vol. 2“ na T1 (v. Boehn, 4. 8.) preto môže byť číslo **registratúry Ober-Commanda**.
- **Kandidáti na overenie obalov (staré prečiarknuté číslo „5“):**
  - RM 1/528 (XVII.1.1.13, Formation der Seestreitkräfte 1870)
  - RM 1/529 a RM 1/531 (13a Bd. 1 a Bd. 3)
  - RM 1/2317 (14 Bd. 1, júl 1870, nedigitalizovaný)
  - ostatné spisy XVII.1.1.x s rokom 1870 (RM 1/533, 535, 861, 879, 880, 881)
  - Treba hľadať obal „Vol. 2“ z augusta 1870 s prečiarknutým „5“ alebo s pečiatkami „XVII 1.1.5“ na dokumentoch.

### 9.1 Kontrola obalov kandidátov (23. 11. 2026, neúplná)
ID digitalizátov: RM 1/528 `e738cd9e-681b-4384-966f-030f2cc71913`, 529 `29446c39-f2b4-46ce-8de4-b144fd571e8f`, 531 `3b38c34d-be06-443a-aa54-3ef7042f0ca0`, 533 `92be9dcb-155b-4d74-962c-48408c0986fc`, 535 `8080ee99-5ebb-4376-b37d-aeeca90dcda5`, 879 `4f65d0b2-51b9-41ef-9114-d4a6a5e4ebac`, 881 `cfca3469-8d88-4678-b5cc-7a62b6155021`, 861 `a81200bb-9198-46b0-acac-79721ec19906`.
- **RM 1/861:** obal „Ober-Commando der Marine, Acta“, od júla 1870, Cap. XVII Tit. 1 Sect. 1 No. 12, Vol. 1. Ďalší spis registratúry Ober-Commanda, popri RM 1/2318.
- V náhľadoch: RM 1/528, 529, 531 a 535 majú obaly „Marine-Ministerium“ (Reponirt). RM 1/879 a 881 nemajú obal na snímkach 1–2. Čísla na obaloch 528–535 som pri tomto rozlíšení neprečítal.
- Prehliadač pri otváraní plných obrázkov obalov opakovane zamrzol, preto je kontrola neúplná.

## 10. NÁJDENÉ: úplný dešifrát T1 (FB 1190) — RM 1/535, fol. 146 (24. 11. 2026)
- **RM 1/535** (Marine-Ministerium, „Das Anerbieten von persönlichen Dienstleistungen und von Erfindungen“, júl – sept. 1870). Obal má „Cap. XVII Tit. 1 Sect. 1 No. ~~15~~ 19, Vol. 1, Cont. Vol. 2“. Pôvodné číslo je teda **XVII.1.1.15**. Poznámka na T1 („XVII 1.1.5“) je skrátený alebo zle prečítaný zápis „1.1.15“.
- **Fol. 146 (sn. 302):** „Schillig NR. 1/8 70. 1h 4m Nm., pr. 2/8 70 … **Dechiffrirt durch Maj. v. Boehn**“, dole „ad acta B. d. 4. 8. 70 M. M.“, ceruzkou „**FB 1190** Schillig“, pečiatka **XVII 1.1.15**.
- Text:
  > Marine Ministerium Berlin. Wolle die Marine Schiffe oder Kriegsmaterial im Auslande erwerben, dann wird eine discrete Mittelsperson nothwendig sein. Ob Oaksmith der richtige Mann ist, kann ich nicht beurtheilen. Brief geht heute ab. Jachmann.
- Posledné slová „Brief geht heute ab“ sú na páske T1 v otvorenom texte. Šifrovaných je 41 skupín.

### Zarovnanie T1 (41 skupín)
| # | skupina | slovo | # | skupina | slovo |
|---|---|---|---|---|---|
| 1 | 15327 | Wolle(n) | 22 | 9189 | Person |
| 2 | 291 | die/das | 23 | 8570 | nothwendig |
| 3 | 7828 | Marine(-Min.) | 24 | 11392 | sein |
| 4 | 11034 | Schiff | 25 | 154 | . |
| 5 | 95 | -e | 26 | 8750 | ob |
| 6 | 8794 | oder | 27–31 | 8708 419 10640 7516 5080 | O-ak-s-mit-h |
| 7 | 6639 | Krieg(s)- | 32 | 2829 | der |
| 8 | 104 | -s- | 33 | 10294 | richtig |
| 9 | 7681 | Material | 34 | 3240 | -e |
| 10 | 5831 | im | 35 | 7329 | Mann |
| 11 | 1065 | Ausland(e) | 36 | 5787 | ist |
| 12 | 3764 | erwerben | 37 | 6577 | kann |
| 13 | 26 | , | 38 | 172 | es/ich (?) |
| 14 | 2732 | dann | 39 | 8504 | nicht |
| 15 | 15103 | wird | 40 | 1887 | beurtheilen |
| 16 | 172 | es (?) | 41 | 25 | koniec |
| 17 | 3359 | eine | | | |
| 18 | 2938 | discret- | | | |
| 19 | 87 | -e | | | |
| 20 | 7938 | Mittel- | | | |
| 21 | 105 | -s- | | | |

- Zarovnanie je bez medzier a 1:1. Všetky nové lexikálne heslá ležia v očakávanom abecednom pásme (Ausland 1065 < betreffend 1857 < beurtheilen 1887; dann 2732 < der 2829 < discret 2938 < durch 3024; ein 3345 < eine 3359 < einen 3360; Krieg 6639 < Material 7681; Mittel 7938 < Mittheilung 7953; nebst 8453 < nicht 8504 < nothwendig 8570 < ob 8750; wird 15103 < wolle 15327 < zu 15923).
- **Potvrdené nezávisle** (predtým B/C): 8750 = ob, 2829 = der, 3240 = e, 5787 = ist (aj T4:36 „angekauft … ist“), 105 = -s, 9189 = Person, 8794 = oder, Oaksmith = 8708/8709 419 10640 7516 5080.
- **Nové:** 15327, 291, 11034, 6639, 7681, 5831, 1065, 3764, 2732, 15103, 3359, 2938, 7938, 8570, 11392, 10294, 7329, 6577, 8504, 1887. Nízke skupiny 25, 26, 87, 95, 104, 154 a 172 tvoria gramatickú a interpunkčnú sekciu.
- Kódová kniha: `data/codebook-v5.tsv` (v4 je nahradená).
- **Ďalší krok:** RM 1/535 (559 snímok) obsahuje „Entzifferungen“ aj ďalších telegramov (napr. fol. 65 London 25. 7., fol. 104 London 28. 7.). Prejsť zvyšok spisu (sn. 305–559) a RM 1/529, 531, 532, 534 a hľadať ďalšie dešifráty s „FB“ číslami, ku ktorým by mohli existovať číselné originály.

### 10.1 Prehliadka zvyšku RM 1/535 (sn. 305–559) a začiatku RM 1/529 (24. 11. 2026)
- **RM 1/535, fol. 186 (sn. 382):** „Abschrift“ dešifrátu T2. „Berlin von Schilling 8 SS 4 W. 34 Gr. 2:05 N. … (: dechiffrirt durch Major v. Boehn :)“, text zhodný s dešifrátom na RM 1/1887 fol. 3. Dole je **FB 1246**, rovnaké číslo ako na T2. Potvrdzuje to, že dešifráty Jachmannových telegramov sa zakladali do XVII.1.1.15 (dnes RM 1/535).
- Ďalšie telegramy v tejto časti spisu sú v **otvorenom texte**:
  - fol. 171 (sn. 352): Wilhelmshaven 4. 8., Mosle (Bremen) o nákupe avíz v Anglicku a o úvere Bremer Bank
  - fol. 204 (sn. 418): Jachmann, Schillig 17. 8., o nákupe kolesových parníkov, poznámka „An Mosle telegraphirt“
  - fol. 160 (sn. 330): koncept „Staatsdepesche“ pre Maj. Roerdansz do Londýna, 8. 8.
- Ďalšie dešifráty z Schilligu s číslom FB som v sn. 305–559 nenašiel. Dešifrát T3 (FB 1248) ani T4 z 9. 8. v RM 1/535 zatiaľ nie je. Môže byť medzi snímkami 383–420, ktoré som prezrel len v náhľade, alebo v RM 1/2318.
- **RM 1/529** (XVII.1.1.13a Bd. 1, júl 1870): register (sn. 4–8) zaznamenáva aj „Chiffre-Telegramm an Prinz Adalbert nach Dartmouth“ (12. 7.). Sn. 14 je „Staats-Depesche“ Jachmanna princovi Adalbertovi s kódmi **signálnej knihy** (OUH, IFN, TZ, DMG, PCZ, BRA), teda nie s číselným kódom. Sn. 1–180 som prezrel v náhľade, ďalšie číselné telegramy som nenašiel.
- **Neprezreté:** RM 1/529 sn. 181–491, RM 1/531, 532, 533, 534, 861, 879, 881 (snímky sú stiahnuté v `/home/claude/rm2/img*`).

### 10.2 Prehliadka RM 1/529 (sn. 181–491), 531, 532, 533, 534, 861, 879, 881 (24. 11. 2026)
- **Metóda:** automaticky som vybral všetky telegrafné formuláre a pásky (rozpoznané podľa formátu na šírku): 529: 93, 531: 80, 532: 84, 533: 10, 534: 2, 861: 32, 879: 1, 881: 1. Prezrel som ich vo výrezoch so zvýšeným kontrastom.
- **Výsledok:** ani jeden telegram nemá číselné ani písmenové šifrové skupiny a ani jeden nenesie poznámku „Dechiffrirt“. Všetky sú v otvorenom texte. Ide o tlačené pásky Hughesovho prístroja (Jachmann, Przewisinsky, Heldt, Mosle, Merck, Abendroth) a ručne písané koncepty a prijímacie formuláre (Kühne, Galster, Kinderling, Schau, Olberg).
- **Obsah zväzkov:**
  - 529 = júl 1870 (mobilizácia, uvedenie lodí do služby)
  - 531 = november 1870 – február 1871
  - 532 = marec – jún 1871 (demobilizácia)
  - 533 = angažovanie kuričov a strojníkov 1870
  - 861 = lekári 1870
  - 879 = od marca 1869, XVII.1.1.12
  - 881 = zabezpečenie lodeníc 1870
- **Registratúrna poznámka:** obal **RM 1/534** nesie „Fortsetzung von XVII 1.1.15 Vol. 1 …“. Potvrdzuje to, že rada XVII.1.1.15 (dnes RM 1/535) existovala a mala pokračovanie. Čítanie „1.1.15“ v poznámke na T1 je tým podporené.
- **Záver:** v doteraz dostupných spisoch ministerstva je z Jachmannových číselných telegramov dešifrát iba pri T1 (RM 1/535/302) a pri T2 (RM 1/1887 fol. 3 a kópia RM 1/535/382). T3 (FB 1248) a T4 majú dešifráty len v RM 1/1887.
- **Zostáva:** neprezreté snímky RM 1/2318 mimo telegrafných formulárov (koncepty a odpisy na výšku). Ďalej nedigitalizované RM 1/2317 (Kriegsbereitschaft Bd. 1, júl 1870) a RM 1/2863 (Batsch/Stosch, korešpondencia s Jachmannom).

## 11. RM 1/2318, sn. 317 (fol. 157): nová písmenová depeša Heldta, vylúštená (24. 11. 2026)
- Prezrel som všetkých 757 snímok RM 1/2318 na výšku (koncepty, odpisy, správy). Iné šifrové texty som nenašiel. Výnimkou je tento formulár, ktorý je vo formáte na výšku, a preto ho predtým automatický výber telegramov nezachytil.
- **Hlavička:** Telegraphie des Nordd. Bundes, № 76, Friedrichsort, 1. 8. 1870, expedované 8:20 dopoludnia. Adresa „Marine-Ministerium Commando-Abtheilung Berlin Leipziger Platz 11“. Podpis **Heldt**.
- Pečiatka „XVII 1.1.10“, „FB 1200“. Poznámka „ad acta B. 17. 8. 70“.
- Na okraji je dobový dešifrát atramentom: „U. e. M. n. C. [?] Dechiffrirung“.
- **Šifra:** 4-písmenové skupiny (asi 43), **heslo ROMA, P = C + ROMA** (A=0). Je to rovnaký smer ako pri Heldtovej L2 a Jachmannovej 4332. Pravidlo „stanice odčítajú, Berlín pripočítava“ (§3) tak má štvrtý doklad.
- **Overené skupiny** (pracovné čítanie, výsledok po dešifrovaní):
  ```
  BQWT VQWN NYZE CLHE   seit mein emle tzte
  WNSR ROVT DNSR J?XA   nber icht uber ar(mi)
  ...
  RZOU BEWC QFUE WAAM NZ   inau ssic htge nomm en
  ```
  Začiatok „Seit meinem letzten Bericht über Armi[rung]“ aj koniec „… in Aussicht genommen“ sa zhodujú s okrajovým dešifrátom. Každá skupina začína fázou kľúča 0.
- **Otvorený text** (zostavený z okrajového dešifrátu a dešifrovania; stred treba skolacionovať):
  > *Seit meinem letzten Bericht über Armirung ist fleißig weiter gearbeitet worden. Morgen werden … [Geschütze?] … Besatzungen vollständig … Redoute … in Aussicht genommen. Heldt.*
- Úplný prepis skupín 9–38 a celé okrajové čítanie zostávajú na ďalšiu prácu. Rukopisné tvary I/J, C/E a A/O sa zamieňajú rovnako ako v depeši 4332.

### 11.1 Prepis a dešifrovanie depeše 2318/317 (24. 11. 2026)
**Postup:**
- Každý riadok skupín som čítal pri zväčšení 3,5×.
- Nejednoznačné tvary som vyberal automaticky. Program (Viterbi) prechádza dvojice zameniteľných písmen a hodnotí výsledok podľa nemeckého trigramového modelu. Zameniteľné sú A/U/Q/O, R/K/S/B, I/J/F/T, C/E/L, N/U, D/S a H/N.
- Nakoniec som výsledok overil voči okrajovému dešifrátu.
- Kľúč ROMA, P = C + ROMA, fáza 0 na začiatku každej skupiny.

| # | čítanie | emendácia | otvorený text |
|---|---|---|---|
| 1–4 | BQWT VQWN NYZE CLHE | — | seit mein emle tzte |
| 5–8 | WNSR ROVT DNSR JDUI | JDAI | nber icht uber armi |
| 9–12 | UGBG REHF UQWS BUUW | AGBG | rung istf leis sigw |
| 13–17 | NUHR PQOR RQ?T N?RO APRN | KQWT NFKO APSN | eitr gear beit etwo rden |
| 18–20 | VAFG NZRE APRN | NZKE APSN | morg enwe rden |
| 21–27 | ?OSF AA?S NZBO LTAA U?GO ?UST ?Q?D | — | ? ? enno chma l?so ?iet ? (**nevylúštené**) |
| 28–29 | NEOT FGBG | IGBG | esat zung |
| 30–31 | ???? ???? | — | (voll st) — nečitateľné, doplnené podľa okraja |
| 32–35 | JOBD RSPA DQWH NDBE | JQBD, DQWN | aend igba uein erne |
| 36–39 | DQBR NPCA CQEB NDVA | NPCU, CQCB | uenr edou teob erha |
| 40–43 | UNXA NSSR RQFG RZOU | (RQFG ?) | lbja eger ?erg inau |
| 44–47 | BEWC QFUE WAAM NZ | — | ssic htge nomm en |

**Otvorený text:**
> *Seit meinem letzten Bericht uber Armirung ist fleissig weit[e]r gearbeitet worden. Morgen werden [… nochmal(s) …] [B]esatzung [vollst]ändig. Bau einer neuen Redoute oberhalb Jägers[b]erg in Aussicht genommen. Heldt.*

- „weitr“ a „uber“ (bez e) sú v šifrovom texte. Ide o telegrafickú úsporu alebo vynechanie, nie o chybu dešifrovania.
- **Jägersberg** je kopec pri Friedrichsorte. Na okraji som ho predtým čítal ako „Saugeberg“.
- **Emendácie:** 13 z asi 180 písmen. Všetky sú v rámci zámen známych z depeše 4332 (A/U, R/K/S, C/E, H/N).
- **Zostáva:** skupiny 21–27 („morgen werden … nochmal(s) …“) a 30–31. Treba ich čítať z originálu alebo z lepšieho skenu. Okrajový dešifrát je v tomto mieste prekrytý.
