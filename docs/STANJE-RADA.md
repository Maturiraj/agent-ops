# Stanje rada

Snimka 26. 12. 2026. u 13:48 UTC. Izrađuje je `alati/stanje_rada.py`.

Popis služi da se ništa ne izgubi. Nije redoslijed spajanja. Grana ispred glavne može sadržavati i rad koji je već spojen na drugi način, pa se prije brisanja uspoređuje sadržaj.

| Repozitorij | Spojeno | Otvoreni PR-ovi | Grane bez PR-a |
|---|---:|---:|---:|
| [app](https://github.com/Maturiraj/app) | 39 | 13 | 32 |
| [server](https://github.com/Maturiraj/server) | 26 | 4 | 1 |
| [skripte](https://github.com/Maturiraj/skripte) | 56 | 35 | 17 |
| [ispiti](https://github.com/Maturiraj/ispiti) | 10 | 14 | 3 |
| [sadrzaj](https://github.com/Maturiraj/sadrzaj) | 3 | 6 | 2 |
| [podaci](https://github.com/Maturiraj/podaci) | 0 | 3 | 1 |
| ispitna-baza (privatno) | 0 | 4 | 0 |
| [agent-ops](https://github.com/Maturiraj/agent-ops) | 3 | 0 | 1 |
| [ai-profesor](https://github.com/Maturiraj/ai-profesor) | 13 | 1 | 2 |
| [ai-agenti](https://github.com/Maturiraj/ai-agenti) | 5 | 0 | 1 |
| [racuni](https://github.com/Maturiraj/racuni) | 4 | 6 | 0 |
| [pretplate](https://github.com/Maturiraj/pretplate) | 20 | 1 | 3 |
| [dashboard](https://github.com/Maturiraj/dashboard) | 4 | 2 | 0 |
| [game](https://github.com/Maturiraj/game) | 2 | 5 | 2 |
| [kalkulator](https://github.com/Maturiraj/kalkulator) | 5 | 3 | 2 |
| [prijemni](https://github.com/Maturiraj/prijemni) | 11 | 3 | 1 |
| [medicinar](https://github.com/Maturiraj/medicinar) | 10 | 2 | 3 |
| [roditelji](https://github.com/Maturiraj/roditelji) | 12 | 1 | 1 |
| [plan-ucenja](https://github.com/Maturiraj/plan-ucenja) | 8 | 2 | 1 |
| [checklist](https://github.com/Maturiraj/checklist) | 5 | 1 | 1 |
| [termini](https://github.com/Maturiraj/termini) | 3 | 0 | 0 |
| [atlas](https://github.com/Maturiraj/atlas) | 4 | 0 | 0 |
| [formule](https://github.com/Maturiraj/formule) | 5 | 0 | 1 |
| [naslovnica](https://github.com/Maturiraj/naslovnica) | 8 | 5 | 2 |
| [preloader](https://github.com/Maturiraj/preloader) | 7 | 2 | 1 |
| [administracija](https://github.com/Maturiraj/administracija) | 11 | 1 | 1 |
| [maturiraj-eng-audio](https://github.com/Maturiraj/maturiraj-eng-audio) | 2 | 0 | 0 |
| **Ukupno** | **276** | **114** | **79** |

## app

| PR | Naslov | Grana | Zadnja verzija |
|---|---|---|---|
| [#64](https://github.com/Maturiraj/app/pull/64) | chore: zaključaj server, pretplate, ai-profesor, ispiti i skripte | `chore/zakljucaj-pet` | 4731bbd |
| [#63](https://github.com/Maturiraj/app/pull/63) | chore: plan/v1-integracija → main (prijedlog, ne spajati bez odobrenja) | `plan/v1-integracija` | 04b237a |
| [#62](https://github.com/Maturiraj/app/pull/62) | [suvišan] fix: test za gosta na /admin | `fix/test-admin-prijava` | 74990c7 |
| [#53](https://github.com/Maturiraj/app/pull/53) | fix: oznaka računa koristi istu ulogu kao navigacija | `fix/navuserchip-uloga` | 8416eeb |
| [#51](https://github.com/Maturiraj/app/pull/51) | fix: opis besplatnog plana u podnožju | `fix/footer-opis-plana` | 613b4a6 |
| [#50](https://github.com/Maturiraj/app/pull/50) | feat: dojava neuhvaćenih kvarova | `feat/dojava-kvarova` | 1798860 |
| [#43](https://github.com/Maturiraj/app/pull/43) | feat: stranice grešaka, sitemap, robots, manifest i ikone | `feat/stranice-gresaka-i-seo` | 904db0b |
| [#42](https://github.com/Maturiraj/app/pull/42) | fix: footer i nacrti pravnih stranica | `fix/footer-i-pravne-stranice` | e291500 |
| [#36](https://github.com/Maturiraj/app/pull/36) | chore: add P0 runtime acceptance gate | `chore/p0-runtime-provjera` | db6bc6e |
| [#20](https://github.com/Maturiraj/app/pull/20) | fix(agents): preserve server identity and block unmetered calls | `fix/agents-fail-closed-usage` | a50a240 |
| [#19](https://github.com/Maturiraj/app/pull/19) | test(ai): include usage ledger SQL checks in npm test | `fix/ai-usage-ledger-test-discovery` | 8e92c81 |
| [#18](https://github.com/Maturiraj/app/pull/18) | test(security): reconcile P0 status and add runtime acceptance gate | `fix/p0-runtime-acceptance-reconcile` | ebb61be |
| [#12](https://github.com/Maturiraj/app/pull/12) | Fix application lint failures and React lifecycle regressions | `fix/application-lint-baseline` | 3cc1635 |

Grane bez otvorenog PR-a, s commitovima kojih nema na glavnoj grani:

- `chore/ci` (c160aa8), commita ispred: 1
- `chore/izdanje-4584bd5410-ffad2c968649` (1920011), commita ispred: 1
- `chore/jednokratno-uklanjanje` (2362bca), commita ispred: 1
- `chore/vlasnistvo-racuni` (6b72d44), commita ispred: 1
- `chore/zakljucaj-module` (a9756da), commita ispred: 18
- `claude/sharp-cerf-pno4pm` (22423fb), commita ispred: 31
- `docs/ai-usage-workflow-design` (707bfd9), commita ispred: 1
- `feat/agent-workflow-reviewed` (1c754be), commita ispred: 69
- `feat/discere-free-exam-mode` (e42175a), commita ispred: 5
- `feat/discere-full-exam-coverage` (c5d37ca), commita ispred: 68
- `feat/exam-secrets-phase0` (9211226), commita ispred: 1
- `feat/exam-secrets-phase1-eng` (c698f80), commita ispred: 4
- `feat/gost-i-greske-proxy` (5a0992c), commita ispred: 20
- `feat/gostujuci-ispit-proxy` (6bc3383), commita ispred: 1
- `feat/obiteljski-racun` (d2edb88), commita ispred: 3
- `feat/obiteljski-racun-v1` (88fef78), commita ispred: 3
- `fix/admin-pragovi-prijava` (bac9913), commita ispred: 6
- `fix/build-and-csp` (a85c264), commita ispred: 1
- `fix/cijene-iz-izvora` (ae2182c), commita ispred: 1
- `fix/hrv-simulator` (409bd66), commita ispred: 10
- `fix/react-lint` (ee0a907), commita ispred: 1
- `fix/roditelj-ucenicke-stranice` (b669268), commita ispred: 11
- `fix/sigurnosni-audit` (96deee0), commita ispred: 1
- `fix/t1-billing-rls` (13fbea6), commita ispred: 18
- `fix/ujednacena-provjera-putanje` (e157ef9), commita ispred: 4
- `fix/zastavice-u-klijentu` (79bc8f3), commita ispred: 20
- `plan/admin-06-telemetrija` (c3c95f0), commita ispred: 1
- `plan/v1-01-sastav` (76b543e), commita ispred: 1
- `plan/v1-05-navigacija` (19c03f5), commita ispred: 1
- `temp-check` (c5d37ca), commita ispred: 68
- `wip/laptop-spas-20261121` (5fae208), commita ispred: 1
- `wip/provjera-napretka` (67d119c), commita ispred: 1

## server

| PR | Naslov | Grana | Zadnja verzija |
|---|---|---|---|
| [#30](https://github.com/Maturiraj/server/pull/30) | Uskladi datoteke migracija s poviješću baze | `claude/sharp-cerf-pno4pm` | 744628c |
| [#23](https://github.com/Maturiraj/server/pull/23) | fix: roditelj čita sažetak | `fix/roditelj-citanje` | 3d7bb8d |
| [#20](https://github.com/Maturiraj/server/pull/20) | fix: usklađivanje prava čitanja studija | `fix/citanje-studija` | 3fecd81 |
| [#15](https://github.com/Maturiraj/server/pull/15) | fix: usklađivanje prava za spremljene usporedbe | `fix/spremljene-usporedbe` | 9a6cca7 |

Grane bez otvorenog PR-a, s commitovima kojih nema na glavnoj grani:

- `fix/dozvole-baze` (de229e2), commita ispred: 1

## skripte

| PR | Naslov | Grana | Zadnja verzija |
|---|---|---|---|
| [#93](https://github.com/Maturiraj/skripte/pull/93) | Hrvatske skripte: besplatne uz račun, bez starih naplata i ograničenja | `fix/hrv-besplatne-skripte` | c8ceb42 |
| [#92](https://github.com/Maturiraj/skripte/pull/92) | feat(biologija): poglavlja B17–B22 | `feat/biologija-b17-b22` | c946336 |
| [#91](https://github.com/Maturiraj/skripte/pull/91) | Fizika · 7 crteža iz starih skripti | `feat/fiz-crtezi` | fc6ab48 |
| [#90](https://github.com/Maturiraj/skripte/pull/90) | Povijest · sheme iz starih skripti | `feat/pov-crtezi` | 11b15f0 |
| [#89](https://github.com/Maturiraj/skripte/pull/89) | Geografija · 10 crteža iz starih skripti, precrtani za mobitel | `feat/geo-crtezi` | 4e6175f |
| [#88](https://github.com/Maturiraj/skripte/pull/88) | feat(njemacki): čitanje i slušanje A11–A15 | `feat/jezici-njemacki-3` | ec53240 |
| [#87](https://github.com/Maturiraj/skripte/pull/87) | feat(filozofija): poglavlja 13–18 | `feat/filozofija-13-18` | 8cbb5f3 |
| [#86](https://github.com/Maturiraj/skripte/pull/86) | feat(politika): Politika i gospodarstvo, poglavlja 13–18 | `feat/pig-13-18` | cfcc2d4 |
| [#85](https://github.com/Maturiraj/skripte/pull/85) | Kemija · dopunska poglavlja 6 do 10 | `feat/kemija-dopune-2` | 7e16ee2 |
| [#84](https://github.com/Maturiraj/skripte/pull/84) | Sociologija · dopunska poglavlja 7 do 12 | `feat/sociologija-dopune-2` | 8b8f72f |
| [#83](https://github.com/Maturiraj/skripte/pull/83) | Biologija · poglavlja 11 do 16: biljka, homeostaza, probava, disanje, izlučivanje, živčani sustav | `feat/biologija-b11-b16` | 10b6d52 |
| [#82](https://github.com/Maturiraj/skripte/pull/82) | Biologija · poglavlja 6 do 10: srodnost, prilagodbe, enzimi, fotosinteza, disanje | `feat/biologija-b06-b10` | eec7e83 |
| [#81](https://github.com/Maturiraj/skripte/pull/81) | feat(filozofija): poglavlja 7–12 | `feat/filozofija-07-12` | dff47ec |
| [#80](https://github.com/Maturiraj/skripte/pull/80) | feat(politika): Politika i gospodarstvo, poglavlja 7–12 | `feat/pig-07-12` | 8ffd5bd |
| [#79](https://github.com/Maturiraj/skripte/pull/79) | feat(njemacki): poglavlja A06–A10 | `feat/jezici-njemacki-2` | 98dc4da |
| [#77](https://github.com/Maturiraj/skripte/pull/77) | Kemija · dopunska poglavlja 1 do 5 | `feat/kemija-dopune-1` | 25f7875 |
| [#76](https://github.com/Maturiraj/skripte/pull/76) | feat(politika): skripta Politike i gospodarstva, poglavlja 1–6 | `feat/pig-01-06` | 07c8c45 |
| [#75](https://github.com/Maturiraj/skripte/pull/75) | Sociologija · dopunska poglavlja 1 do 6 | `feat/sociologija-dopune-1` | 51423a3 |
| [#74](https://github.com/Maturiraj/skripte/pull/74) | feat(filozofija): poglavlja 1–6 na zajedničkom kosturu | `feat/filozofija-01-06` | 1ce7131 |
| [#73](https://github.com/Maturiraj/skripte/pull/73) | feat(njemacki): predložak za strane jezike i poglavlja A01–A05 | `feat/jezici-njemacki` | f7cdba2 |
| [#72](https://github.com/Maturiraj/skripte/pull/72) | Skripte · zajednički kostur, četiri obitelji i izrada predmeta iz podataka | `feat/kostur-lekcija` | 0d8a627 |
| [#71](https://github.com/Maturiraj/skripte/pull/71) | Biologija · poglavlja 2 do 5: biomolekule, stanica, membrana, virusi | `feat/biologija-b02-b05` | 59d1ec4 |
| [#70](https://github.com/Maturiraj/skripte/pull/70) | Sociologija · bez procjena bodova i učestalosti po poglavlju | `feat/soc-arhiva-2027` | f1ba113 |
| [#68](https://github.com/Maturiraj/skripte/pull/68) | Hrvatski · lekcije za obvezatna djela (H33, H34) i za 37 kataloških zahtjeva | `feat/hrv-obvezatna-djela` | 3756be2 |
| [#67](https://github.com/Maturiraj/skripte/pull/67) | Hrvatski · točni podatci o Stipančićima i Kiklopu, AI profesor u H20 i H21 i tvrdnje bez izvora | `fix/hrv-djela-i-ai` | a31e583 |
| [#66](https://github.com/Maturiraj/skripte/pull/66) | Biologija · prvo poglavlje i raspored cijeloga kataloga | `feat/biologija-skripta` | 617ebd6 |
| [#62](https://github.com/Maturiraj/skripte/pull/62) | Hrvatski H01–05 / Obrazloži 25 odgovora i omogući nastavak nakon čitanja | `fix/hrv-obrazlozenja-1` | 1731f30 |
| [#31](https://github.com/Maturiraj/skripte/pull/31) | feat(etika): skripta s vodičem i 17 poglavlja | `feat/etika-stare-skripte` | 6898b72 |
| [#30](https://github.com/Maturiraj/skripte/pull/30) | Fizika · 36 poglavlja i dopune iz arhive | `feat/fizika-skripta` | 3d850b6 |
| [#29](https://github.com/Maturiraj/skripte/pull/29) | feat: 20 poglavlja kemije | `feat/kemija-stare-skripte` | 1409d96 |
| [#12](https://github.com/Maturiraj/skripte/pull/12) | fix: skripta iz hrvatskoga prema katalogu 2026./2027. | `fix/hrv-matura-2027` | 5a6cc6f |
| [#11](https://github.com/Maturiraj/skripte/pull/11) | feat: skripta za Psihologiju prema katalogu 2026./2027. | `feat/psihologija-skripta` | 2043946 |
| [#8](https://github.com/Maturiraj/skripte/pull/8) | feat: add informatics skripta aligned with the 2026/2027 catalogue | `feat/informatika-skripta` | aa1b6c9 |
| [#7](https://github.com/Maturiraj/skripte/pull/7) | feat: skripta za Povijest prema katalogu 2026./2027. | `feat/povijest-skripta` | a5cbfb5 |
| [#6](https://github.com/Maturiraj/skripte/pull/6) | fix: resolve lint errors and React state regressions | `fix/lint-i-react` | a279129 |

Grane bez otvorenog PR-a, s commitovima kojih nema na glavnoj grani:

- `feat/biologija-b23-b28` (f31e790), commita ispred: 35
- `feat/eti-arhiva-2027` (e133118), commita ispred: 2
- `feat/filozofija-19-24` (6722a1b), commita ispred: 8
- `feat/filozofija-skripta` (1da1923), commita ispred: 7
- `feat/kemija-dopune-3` (7d331d3), commita ispred: 7
- `feat/pig-19-23` (04fcc37), commita ispred: 6
- `feat/sociologija-stare-skripte` (350a130), commita ispred: 2
- `fix/hrv-obrazlozenja-6` (373ecf1), commita ispred: 1
- `fix/react-lint` (d01b69a), commita ispred: 18
- `snimke/biologija-b01` (fb10327), odvojena povijest
- `wip/alati-hrv` (5c103ac), commita ispred: 1
- `wip/eti-ispravci` (8daae45), commita ispred: 10
- `wip/log-predlosci` (4a0e077), commita ispred: 3
- `wip/njemacki-b` (483114e), commita ispred: 21
- `wip/upute-fil` (6272f9a), commita ispred: 1
- `wip/upute-pig-log` (68073da), commita ispred: 1
- `wip/upute-skripte` (39de176), commita ispred: 1

## ispiti

| PR | Naslov | Grana | Zadnja verzija |
|---|---|---|---|
| [#25](https://github.com/Maturiraj/ispiti/pull/25) | Autorski kvizovi u skriptama: oznaka i usporedba sa službenim ispitima | `feat/autorska-oznaka-skripti` | 0290d41 |
| [#24](https://github.com/Maturiraj/ispiti/pull/24) | feat: napomena uz ispit iz matematike bez službenog ključa | `fix/mat-kljuc-nije-objavljen` | d0d02a5 |
| [#23](https://github.com/Maturiraj/ispiti/pull/23) | chore: broj zatvorenih pitanja sociologije za 2019. godinu | `fix/sociologija-otvorena` | 1ac73f6 |
| [#22](https://github.com/Maturiraj/ispiti/pull/22) | Matematika na zajedničkim ispitnim rutama | `feat/matematika-na-posluzitelju` | ce63f7d |
| [#21](https://github.com/Maturiraj/ispiti/pull/21) | fix: izvorni tekst zadataka iz engleskog, viša razina (208 pitanja) | `fix/eng-tekst-knjizice` | e41fc51 |
| [#20](https://github.com/Maturiraj/ispiti/pull/20) | Zajednički kostur ispita i uvoz iz ispitne baze | `feat/ispitni-kostur` | facaf02 |
| [#19](https://github.com/Maturiraj/ispiti/pull/19) | Pravilo za autorske kvizove u skriptama | `feat/pravilo-autorskih-kvizova` | 7b3116a |
| [#18](https://github.com/Maturiraj/ispiti/pull/18) | Hrvatski na zajedničkim ispitnim rutama | `feat/hrvatski-na-posluzitelju` | 2f628f3 |
| [#17](https://github.com/Maturiraj/ispiti/pull/17) | chore: broj pitanja sociologije usklađen s modulom sadrzaj (1713) | `fix/sociologija-izvornik` | 27c1fce |
| [#15](https://github.com/Maturiraj/ispiti/pull/15) | Provjera gotove aplikacije prema ADR-001 | `feat/provjera-gotove-aplikacije` | 3c2e267 |
| [#14](https://github.com/Maturiraj/ispiti/pull/14) | Uskladi ključeve engleskog s NCVVO-om | `fix/eng-2023-ncvvo` | bd8b46d |
| [#9](https://github.com/Maturiraj/ispiti/pull/9) | AI u simulatoru samo uz Pro | `feat/pro-simulator` | 7fff693 |
| [#8](https://github.com/Maturiraj/ispiti/pull/8) | Dopuni sigurnosni popis za nastavne kvizove Povijesti, Fizike i Psihologije | `chore/baseline-povijest` | d3d7c6f |
| [#6](https://github.com/Maturiraj/ispiti/pull/6) | fix: resolve lint errors and React state regressions | `fix/lint-i-react` | 57a8482 |

Grane bez otvorenog PR-a, s commitovima kojih nema na glavnoj grani:

- `feat/bod-svima` (37586b7), commita ispred: 11
- `fix/provjera-rokova-2027` (a2c06f7), commita ispred: 1
- `fix/react-lint` (5620d67), commita ispred: 4

## sadrzaj

| PR | Naslov | Grana | Zadnja verzija |
|---|---|---|---|
| [#11](https://github.com/Maturiraj/sadrzaj/pull/11) | feat: matematika jesen 2021. označena kao rok bez službenog ključa | `fix/mat-kljuc-nije-objavljen` | ebf42a6 |
| [#10](https://github.com/Maturiraj/sadrzaj/pull/10) | fix: ogledni odgovori sociologije prema službenom ključu (2013.–2025.) | `fix/sociologija-otvorena` | 51183bd |
| [#9](https://github.com/Maturiraj/sadrzaj/pull/9) | fix: izvorni tekst zadataka iz engleskog, viša razina (208 pitanja) | `fix/eng-tekst-knjizice` | 26a5414 |
| [#8](https://github.com/Maturiraj/sadrzaj/pull/8) | fix: sociologija prema ispitnim knjižicama (1713 pitanja, 196 objašnjenja) | `fix/sociologija-izvornik` | 708388b |
| [#7](https://github.com/Maturiraj/sadrzaj/pull/7) | Uskladi sociologiju, matematiku i engleski s ključevima NCVVO-a | `fix/provjera-ncvvo` | 3f20077 |
| [#4](https://github.com/Maturiraj/sadrzaj/pull/4) | feat: store explanations for closed sociology questions | `feat/objasnjenja-sociologija` | 05f0967 |

Grane bez otvorenog PR-a, s commitovima kojih nema na glavnoj grani:

- `fix/eng-2023-r26` (f21894e), commita ispred: 1
- `fix/provjera-rokova-2027` (b6523bf), commita ispred: 1

## podaci

| PR | Naslov | Grana | Zadnja verzija |
|---|---|---|---|
| [#3](https://github.com/Maturiraj/podaci/pull/3) | Sociologija · pokrivenost kataloga i prijedlog nove podjele | `chore/soc-pokrivenost` | 8554138 |
| [#2](https://github.com/Maturiraj/podaci/pull/2) | Alat za probno spajanje otvorenih PR-ova | `claude/sharp-cerf-pno4pm` | 95e7493 |
| [#1](https://github.com/Maturiraj/podaci/pull/1) | Matura 2027. · povijesna evidencija 35 planova, registar skripti i revizija Hrvatskoga | `feat/rokovi-2027` | f5d13a6 |

Grane bez otvorenog PR-a, s commitovima kojih nema na glavnoj grani:

- `wip/kem-pokrivenost` (56004b8), commita ispred: 91

## agent-ops


Grane bez otvorenog PR-a, s commitovima kojih nema na glavnoj grani:

- `wip/laptop-spas-20261121` (65bf07a), commita ispred: 1

## ai-profesor

| PR | Naslov | Grana | Zadnja verzija |
|---|---|---|---|
| [#12](https://github.com/Maturiraj/ai-profesor/pull/12) | feat: AI profesor odgovara iz baze znanja (isključeno) | `feat/baza-znanja` | 07368bd |

Grane bez otvorenog PR-a, s commitovima kojih nema na glavnoj grani:

- `fix/react-lint` (66c7c5b), commita ispred: 1
- `fix/testovi-budzeta` (5d469d7), commita ispred: 2

## ai-agenti


Grane bez otvorenog PR-a, s commitovima kojih nema na glavnoj grani:

- `fix/zastita-agenata` (7cc6bc5), commita ispred: 1

## racuni

| PR | Naslov | Grana | Zadnja verzija |
|---|---|---|---|
| [#9](https://github.com/Maturiraj/racuni/pull/9) | feat: učenik ukida uvid roditelja | `feat/povuci-pristanak` | d77411d |
| [#8](https://github.com/Maturiraj/racuni/pull/8) | feat: promjena uloge računa na /racun | `feat/promjena-uloge` | a30ff6d |
| [#7](https://github.com/Maturiraj/racuni/pull/7) | feat: trajno brisanje računa na /racun | `feat/brisanje-racuna` | c718b43 |
| [#6](https://github.com/Maturiraj/racuni/pull/6) | feat: preuzimanje vlastitih podataka na /racun | `feat/izvoz-podataka` | 3d23244 |
| [#5](https://github.com/Maturiraj/racuni/pull/5) | fix: jedna adresa aplikacije u prijavi i pozivima | `fix/kanonska-adresa` | f8994c2 |
| [#4](https://github.com/Maturiraj/racuni/pull/4) | fix: učenici s /login idu na /prijava, admin prijava radi | `fix/login-ucenici` | e94f206 |

## pretplate

| PR | Naslov | Grana | Zadnja verzija |
|---|---|---|---|
| [#13](https://github.com/Maturiraj/pretplate/pull/13) | fix: prava i ponuda planova | `fix/ponuda-planova` | 9910f39 |

Grane bez otvorenog PR-a, s commitovima kojih nema na glavnoj grani:

- `feat/obiteljski-racun` (bbeebc7), commita ispred: 1
- `fix/nepotvrdene-tvrdnje` (dc83b2d), commita ispred: 1
- `fix/react-lint` (167f6a4), commita ispred: 1

## dashboard

| PR | Naslov | Grana | Zadnja verzija |
|---|---|---|---|
| [#6](https://github.com/Maturiraj/dashboard/pull/6) | feat: Danas ponovi i ispiti odvojeni od vježbi | `feat/danas-ponovi` | b177c2a |
| [#5](https://github.com/Maturiraj/dashboard/pull/5) | feat: show only the subjects a student takes | `feat/samo-moji-predmeti` | 196c644 |

## game

| PR | Naslov | Grana | Zadnja verzija |
|---|---|---|---|
| [#8](https://github.com/Maturiraj/game/pull/8) | feat(game): objašnjenja za sve predmete | `feat/objasnjenja` | 5d70143 |
| [#7](https://github.com/Maturiraj/game/pull/7) | feat(game): vlastiti izgled svakog svijeta | `feat/izgled-svjetova` | 26cc97d |
| [#6](https://github.com/Maturiraj/game/pull/6) | feat(game): matematika i engleski | `feat/matematika-engleski` | 884cc16 |
| [#5](https://github.com/Maturiraj/game/pull/5) | feat(game): jedna besplatna runda dnevno | `feat/dnevna-runda` | 3d29ed0 |
| [#4](https://github.com/Maturiraj/game/pull/4) | feat(game): letni pokretač i ispitna pitanja za 14 predmeta | `feat/pokretac-igara` | f3fb27d |

Grane bez otvorenog PR-a, s commitovima kojih nema na glavnoj grani:

- `claude/sharp-cerf-pno4pm` (cc2e5e2), commita ispred: 1
- `wip/e2e-igre` (7fe4428), commita ispred: 13

## kalkulator

| PR | Naslov | Grana | Zadnja verzija |
|---|---|---|---|
| [#8](https://github.com/Maturiraj/kalkulator/pull/8) | feat: jasna poruka kad je AI limit potrošen | `feat/ai-poruke` | 8101cd7 |
| [#7](https://github.com/Maturiraj/kalkulator/pull/7) | chore: pragovi samo za poslužitelj | `chore/pragovi-server-only` | 696ed3e |
| [#6](https://github.com/Maturiraj/kalkulator/pull/6) | feat: pragovi s poslužitelja | `feat/pragovi-s-posluzitelja` | b8e85dd |

Grane bez otvorenog PR-a, s commitovima kojih nema na glavnoj grani:

- `fix/react-lint` (1b30673), commita ispred: 1
- `wip/azvo-skripte` (98ae000), commita ispred: 1

## prijemni

| PR | Naslov | Grana | Zadnja verzija |
|---|---|---|---|
| [#12](https://github.com/Maturiraj/prijemni/pull/12) | feat: AI uvid na zajedničkom modelu | `feat/ai-modeli` | 57953cd |
| [#11](https://github.com/Maturiraj/prijemni/pull/11) | feat: podaci o studijima s poslužitelja | `feat/podaci-s-posluzitelja` | 62a873c |
| [#9](https://github.com/Maturiraj/prijemni/pull/9) | refactor: obavijesti preko novih funkcija baze (čeka server#14) | `feat/obavijesti-nove-funkcije` | 00abcb5 |

Grane bez otvorenog PR-a, s commitovima kojih nema na glavnoj grani:

- `fix/react-lint` (f78a374), commita ispred: 1

## medicinar

| PR | Naslov | Grana | Zadnja verzija |
|---|---|---|---|
| [#10](https://github.com/Maturiraj/medicinar/pull/10) | fix: podaci o studiju s poslužitelja | `fix/podaci-s-posluzitelja` | 941668d |
| [#9](https://github.com/Maturiraj/medicinar/pull/9) | feat: tjedni pregled na zajedničkom modelu | `fix/pregled-plan-i-ai` | 5c2409a |

Grane bez otvorenog PR-a, s commitovima kojih nema na glavnoj grani:

- `fix/nema-podataka` (8ba08d1), commita ispred: 2
- `fix/react-lint` (f37eb49), commita ispred: 1
- `fix/spremnost-za-prijemni` (e10eb09), commita ispred: 1

## roditelji

| PR | Naslov | Grana | Zadnja verzija |
|---|---|---|---|
| [#10](https://github.com/Maturiraj/roditelji/pull/10) | fix(roditelji): povratak iz portala pretplate u postavke | `fix/roditelji-povratak-portala` | e30129e |

Grane bez otvorenog PR-a, s commitovima kojih nema na glavnoj grani:

- `fix/react-lint` (b618792), commita ispred: 1

## plan-ucenja

| PR | Naslov | Grana | Zadnja verzija |
|---|---|---|---|
| [#10](https://github.com/Maturiraj/plan-ucenja/pull/10) | feat: use the shared AI model choice for study plans | `feat/ai-plan-novi-modeli` | c4f2a67 |
| [#9](https://github.com/Maturiraj/plan-ucenja/pull/9) | feat: plan only the subjects a student takes | `feat/samo-moji-predmeti` | 9882236 |

Grane bez otvorenog PR-a, s commitovima kojih nema na glavnoj grani:

- `fix/react-lint` (67229c2), commita ispred: 1

## checklist

| PR | Naslov | Grana | Zadnja verzija |
|---|---|---|---|
| [#6](https://github.com/Maturiraj/checklist/pull/6) | feat: share the subject choice with the study plan | `feat/samo-moji-predmeti` | 121df70 |

Grane bez otvorenog PR-a, s commitovima kojih nema na glavnoj grani:

- `fix/react-lint` (ff9ccd9), commita ispred: 1

## formule


Grane bez otvorenog PR-a, s commitovima kojih nema na glavnoj grani:

- `fix/react-lint` (b3ff50d), commita ispred: 1

## naslovnica

| PR | Naslov | Grana | Zadnja verzija |
|---|---|---|---|
| [#13](https://github.com/Maturiraj/naslovnica/pull/13) | fix: na naslovnici samo dva primjera studija | `fix/dva-primjera-studija` | 23aa218 |
| [#12](https://github.com/Maturiraj/naslovnica/pull/12) | fix: opis planova na naslovnici | `fix/opis-planova` | dc9d246 |
| [#11](https://github.com/Maturiraj/naslovnica/pull/11) | fix: cijene planova iz zajedničkog izvora | `fix/cijene-iz-izvora` | c6ae71e |
| [#10](https://github.com/Maturiraj/naslovnica/pull/10) | feat: cijene na naslovnici iz getPrice | `feat/cijene-getprice` | 015f822 |
| [#9](https://github.com/Maturiraj/naslovnica/pull/9) | fix: uskladi ponudu planova na naslovnici | `fix/ponuda-planova` | b85f164 |

Grane bez otvorenog PR-a, s commitovima kojih nema na glavnoj grani:

- `fix/react-lint` (ef4d898), commita ispred: 1
- `wip/planovi-i-cijene` (057ebfa), commita ispred: 1

## preloader

| PR | Naslov | Grana | Zadnja verzija |
|---|---|---|---|
| [#9](https://github.com/Maturiraj/preloader/pull/9) | fix: opis planova na uvodnom ekranu | `fix/opis-planova` | 2bf625e |
| [#6](https://github.com/Maturiraj/preloader/pull/6) | fix: uskladi ponudu planova na uvodnom ekranu | `fix/ponuda-planova` | 9c6097d |

Grane bez otvorenog PR-a, s commitovima kojih nema na glavnoj grani:

- `fix/react-lint` (eeb88c0), commita ispred: 1

## administracija

| PR | Naslov | Grana | Zadnja verzija |
|---|---|---|---|
| [#7](https://github.com/Maturiraj/administracija/pull/7) | feat: pregled prijava zadataka i kvarova | `feat/prijave-i-kvarovi` | 2c97277 |

Grane bez otvorenog PR-a, s commitovima kojih nema na glavnoj grani:

- `fix/react-lint` (2dfdc1f), commita ispred: 1
