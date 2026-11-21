# Maturiraj · Lokalni razvoj

Plan: `GLAVNI_PLAN.md`, Git blob `8db18648a69ac50db8eb8944298265d6897a30ec`.
Zadnji cjeloviti app commit: `83fce47c7f115fe3820a75b047d6522a8cc4f6e3` na `plan/v1-integracija`, worktree `v1-integracija`.
Radne kopije su u `C:/Users/PC/Desktop/Maturiraj/.worktrees/`. Zatečena izvorna stabla app, sadrzaj, ispiti i pretplate bila su čista na main. Lokalni plan u agent-ops bio je nepraćen.

| Nalog | Pisac i model | Repo / puni polazni SHA | Grana / radna kopija | Dopuštene putanje | Ugovor / preduvjet | Stanje | Predajni SHA | Integracijski SHA | Zastoj |
|---|---|---|---|---|---|---|---|---|---|
| 1 · Sastav | sastav · gpt-6.2-astra high | app / `0d2bb0d3be7b37f99e18130b8d4906dbda3b8e5f` | `plan/v1-01-sastav` / `01-sastav` | `integration/ownership.json`, `integration/modules.lock.json`, `scripts/integration/` | D7 i pravila integracije | implementirano, neprovjereno | `76b543e4cc8c683f9da0991cc7c8eb61bbc6a027` | `d6019dd37d7a61f729e88c124592e2893d6cf0fb` | — |
| 2 · Katalog | katalog · gpt-6.2-sol medium | sadrzaj / `c6ee99028a7b2f225887db11db5728e74a32e06c` | `plan/v1-02-katalog` / `02-katalog` | `content/discere/bio/{source-manifest,index,topics,taxonomy}.json` | D1/D2, ADR-001, oblik indeksa | implementirano, neprovjereno | `7163f671212bae0903315537f96ec3ae83015ba6` | `78491b5896c7dad152655dccc181623bcb5d8804` | — |
| 3 · Biologija | katalog · gpt-6.2-sol medium | ispiti / `5dd41d15ce1593ba742d2f7970b6b006fa06ee9e` | `plan/v1-03-bio-pokusaj` / `03-bio-pokusaj` | `components/discere/common/{GenericSubjectApp,ExamShell,ExamReview}.jsx`, `lib/discere/{content-loader,exam-client,grade-client,progress,session-store}.js`, `app/api/sim/[subject]/{exam/[examKey],grade}/route.js` | Ugovor naloga 2 primljen | implementirano, neprovjereno | `1374693a1c0a92488e0c9684b347d6b62c674e92` | `2154a8238234b44aec23528f089bb844da36201f` | Trajna idempotencija i arhiva revizija u server valu |
| 4 · Prava | prava · gpt-6.2-sol medium | pretplate / `61b6531e38d3a8ebbecfaabc809f27a3ff864ed4` | `plan/v1-04-prava` / `04-prava` | `lib/entitlements.js`, `lib/billing/{getEffectiveTier,requirePro,subscriptions,checkoutPlans}.js` | D4/D5 i postojeći tierovi | implementirano, neprovjereno | `aacc4e63d1c282fab97b1dd680d8de2361e4e9f1` | `7d8caa2fb6f786ba6e227c7dca4637cf2fc833e8` | — |
| 5 · Navigacija | prava · gpt-6.2-sol medium | app / `0d2bb0d3be7b37f99e18130b8d4906dbda3b8e5f` | `plan/v1-05-navigacija` / `05-navigacija` | `components/layout/{Nav.jsx,NavUserChip.jsx,navigation.js,Nav.module.css}`, `app/layout.jsx` | D6 i mapiranje naloga 4 primljeno | implementirano, neprovjereno | `19c03f54eb50ece5dd00f0d15322e4af4eb07b2c` | `83fce47c7f115fe3820a75b047d6522a8cc4f6e3` | Roditeljski pristup i dodatna povratna odredišta naplate zasebno |

Početni sastav preuzeo je nalog 1. Završne provjere provode se nakon dovršetka aplikacije.

- Nalog 2 javio je ključ `2026_ljeto` i reviziju `sha256:ee284a4fa77a1675c2b7fe5b1c8c111a206b484765c6f833ecc3a9e50806e8ef`. Javni indeks ima `revision` i `capabilities`; `level: null` normalizira se u `single`.
- Nalog 4 javio je ugovor `FEATURES`, `canAccess(feature, context)` i `getAccessDecision(feature, context)` s poljima `allowed`, `reason`, `requiredTier`, `currentTier`.

- Nalog 2: četiri dopuštene JSON datoteke, QA kandidat `2026_ljeto`. Četiri sljedeća roka za prikupljanje službenih izvora i utvrđivanje statusa medija su `2026_jesen`, `2025_jesen`, `2025_ljeto`, `2024_jesen`.
- Nalog 3 preuzeo je oslobođeni pisac kataloga. Pokušaj otvaranja nove niti Astra high odbijen je zbog ograničenja ukupnog broja niti. Dostupni Codex Sol medium nastavlja u postojećoj niti.

- Nalog 4: `lib/entitlements.js`, `lib/billing/subscriptions.js`. Ugovor uključuje `DISCERE_EXAM_RESULT`, `FREE_PRACTICE_LIST_LIMIT = 3` i `hasCapabilityTier`. Nalog 5 preuzeo je isti pisac nakon lokalnog commita 4.

- Migracija potrošača prava: `ispiti` (Discere entitlements/modes, GET/grade, check-access/ask-ai, ai-simulator, paywall i ulazi simulatora), `ai-profesor` (AI rute i stranica), `plan-ucenja` (`generate-study-plan`), `roditelji` (child-dashboard, `useParentData`, `parentAdapter`) i `app` (proxy i navigacija). Checkout i budžet čekaju kasnije naloge.

- Nalog 1: `integration/ownership.json`, `integration/modules.lock.json`, `scripts/integration/{compose.py,README.md}`. Ugovor `plan-v1`, audio `eng-audio-v1`. Početni slijed migracija sadrži zatečenu dvostruku verziju `20260922000000` za kasniji nalog servera.

- Za kasnije vlasnike: roditeljski `proxy.js` još ima DEV_BYPASS, roditeljski CTA provjerava paket roditelja, a `lib/billing/fromMap.js` treba povratne ključeve za profesora i Atlas.

- Pauza nakon razgovora o postojećim simulatorima. Pisci 3 i 5 zaustavljeni s nepredanim radom u svojim radnim kopijama. Integracijska grana je čista na `7d8caa2fb6f786ba6e227c7dca4637cf2fc833e8`.

## Brzina i administratorski pregled

| Nalog | Repo i grana | Polazni SHA | Dopušteno | Predajni SHA | Integracijski SHA |
|---|---|---|---|---|---|
| PERF-01 · odgođeni uvod | naslovnica · `plan/perf-01-naslovnica` | `dde5d7599270215729eb81b479d1d076dd0288e4` | `app/page.jsx` | `77a814ef8158d43bfc5f96fd994c293df20938e0` | `1f31e50a0645ef7cc45a580e39fd57e10a56fa78` |
| ADMIN-01 · izvor metrika | server · `plan/admin-01-metrike` | `279d39f60e042b52ca6b5a7d6aa102088b8cef96` | `supabase/migrations/20261119163143_admin_overview_metrics.sql` | `6c1c14497739e510e135a636445657546cd3ff65` | `3b8a2b24ff24ce5a6a4d30cc59ab2b88b526bea6` |
| ADMIN-02 · pregled i čekanje | administracija · `plan/admin-02-pregled` | `1282560238faff8bb5a1d460b63c45dbcf357075` | `app/admin/{page.jsx,loading.jsx,AdminOverview.module.css}` | `a2ce62890964a070d9f1c9a93bed4e969ed5950a` | `0509f582dbbe9c2a565df2764b415ad1c23f7d0e` |

Status predaja je **implementirano, neprovjereno**. PERF-01 pisac `sastav`, Codex Astra high. ADMIN-01 i ADMIN-02 izradio orkestrator u zasebnim worktreejima. Vlasništvo novih administratorskih putanja zapisano je u integracijskom commitu `35af79a77e58cd46891b34d0bd0ed8c750695037`.

Pripremljene su [specifikacija uloga i ovlasti](ULOGE_I_OVLASTI.md) i [plan bržeg učitavanja](PLAN_UCITAVANJE.md). Nalozi 3 i 5 ostaju pauzirani.

Administratorski pregled ima poslužiteljsku provjeru postojeće uloge, vlastiti prikaz čekanja i agregat aktualnih neanonimnih Auth računa, posjeta, pohranjenih pokušaja i planova. Izračun i prikaz u aplikaciji čekaju primjenu migracije i završnu provjeru. Događaji izvan sadašnjih izvora nisu obuhvaćeni. Uvođenje dodatne telemetrije i jedinstvene zaštite starih admin stranica pripada sljedećim nalozima.

### Proširenje administratorskog pregleda

Orkestrator vodi dodjele, ugovore i sastavljanje predaja. Izvedbu provode zasebni Codex pisci. Zatečena radna migracija i rad na kalendaru predani su piscu u istoj izdvojenoj kopiji.

| Nalog | Pisac | Repo i grana | Polazni SHA | Dopuštene putanje | Stanje |
|---|---|---|---|---|---|
| ADMIN-03 · operativni podaci | katalog · Codex Sol medium | server · `plan/admin-01-metrike`, kopija `admin-01-metrike` | `6c1c14497739e510e135a636445657546cd3ff65` | `supabase/migrations/20261119164003_admin_operations.sql` | implementirano, neprovjereno · predaja `4c61359cf7dcc8bd2e6989e165df11be2af8f173`, čeka integraciju |
| ADMIN-04 · operativni ekrani | prava · Codex Sol medium | administracija · `plan/admin-02-pregled`, kopija `admin-02-pregled` | `a2ce62890964a070d9f1c9a93bed4e969ed5950a` | `app/admin/{page.jsx,loading.jsx,AdminOverview.module.css,Workspace.jsx,actions.js}` | implementirano, neprovjereno · predaja `e89e05a3db721ddf275648a93b78ec01474b0800`, čeka integraciju |
| ADMIN-05 · kalendar | sastav · Codex Astra high | termini · `plan/admin-03-termini`, kopija `admin-03-termini` | `46511fc2dbbee76a2911b0c92e9372c8d2cc408f` | `app/termini/{page.js,Termini2026.jsx}`, `content/termini/matura-2027.json` | implementirano, neprovjereno · predaja `456da3477d7341336bd357a2e573af45badf5b8d`, čeka integraciju |
| ADMIN-06 · telemetrija | katalog · Codex Sol medium | app · `plan/admin-06-telemetrija`, kopija `admin-06-telemetrija` | `0509f582dbbe9c2a565df2764b415ad1c23f7d0e` | `app/components/AnalyticsInitializer.jsx` | implementirano, neprovjereno · predaja `c3c95f04fdd6653cde05b5f82acb44f7e861d5b1`, čeka integraciju |

Redoslijed integracije je operativna baza, kalendar, ekrani i telemetrija. Prije prijenosa evidentirati nove putanje i slijed migracija. Aktivni ugovor uredničke izmjene koristi postojeće očekivano stanje i `expectedVersion` da razlikuje zastarjeli unos od novoga. Javni kalendar čita samo objavljene ispravke. Promjena uloge kroz admin traži posebnu ovlast i dopušta `user` i `editor` za druge neadministratorske račune. Usklađenje naslijeđenih administratorskih provjera i prijenos odobrenja sadržaja u stvarni proces objave dobit će zasebne kartice po vlasnicima.

Nalog MAPA-01 predan je u [operativnoj mapi svih 25 lokalnih repozitorija](PODJELA_REPOZITORIJA.md). Pisac je `sastav`, a proizvodni radni nalozi ostaju zasebni.

Tehnički nalog ADMIN-INTEGRACIJA-01 preuzeo je `prava`. Polazište je `0509f582dbbe9c2a565df2764b415ad1c23f7d0e`; dopuštene su registracije vlasništva i uvoz predaja ADMIN-03, ADMIN-05, ADMIN-04 i nakon njih predane telemetrije ADMIN-06.

Tehnički sastav je predan kao niz zasebnih lokalnih commitova. Izvorne predaje zadržavaju status **implementirano, neprovjereno**.

| Operacija | Integracijski SHA |
|---|---|
| Vlasništvo novih putanja | `f9d0be31b2a082d9e767ac32ff1c4e96d8a71945` |
| ADMIN-03 · server | `bc780ae2ae6d36f20ca4de52205004562fdca2b4` |
| ADMIN-05 · termini | `c97ff5dbe7b17f45d0e19d7081b66028f047ccdb` |
| ADMIN-04 · administracija | `56968a442f0f492b20580d3d5c9e7422db6d87db` |
| ADMIN-06 · app | `3051484c915cb190661a0136d0a836a03ef180f9` |

Potvrđeni su čisto radno stablo, slijed roditelja, dopuštene putanje i zaključane revizije. Migracije nisu primijenjene. Zatečena dvostruka verzija `20260922000000` ostaje za razrješenje prije izvršenja. Telemetrija pokriva dokumentno učitavanje i neobrađene klijentske i medijske greške prijavljenih korisnika. Zaseban emitent za pogrešku predaje i izdavački prijenos uredničkih odluka ostaju zasebni nalozi.

### Migracije i potvrđeni sadržajni ispravci

| Nalog | Pisac | Repo i grana | Polazni SHA | Dopuštene putanje | Stanje |
|---|---|---|---|---|---|
| MIG-01 · dvostruka verzija | sastav · Codex Astra high | server · `plan/mig-01-verzije`, kopija `mig-01-verzije` | `4c61359cf7dcc8bd2e6989e165df11be2af8f173` | dvije migracije `20260922000000_{ai_usage_ledger,sim_progress_attempt_id}.sql` i nova `20260922000001_sim_progress_attempt_id.sql` | implementirano, neprovjereno · predaja `7bddac8bce3458bf7c1d7a8370230c9f7e95e18c`, sastav `5be132dfa0a0b03bc39442ff09528ecaf5ff5362` |
| HRV-01 · šest ključeva | katalog · Codex Sol medium | ispiti · `plan/hrv-01-kljuc`, kopija `hrv-01-kljuc` | `5dd41d15ce1593ba742d2f7970b6b006fa06ee9e` | `app/discere/hrvatski/simulator/data/{exams/exam2025.js,distraktoriData.js}` | implementirano, neprovjereno · predaja `da827e9a9fddd625234f18a37ef5dda3234922aa`, sastav `62347a32c5fa752d3e608f82a0177764aa42a552` |
| SKRIP-01 · službene upute | prava · Codex Sol medium | skripte · `plan/skrip-01-upute`, kopija `skrip-01-upute` | `14477f48464faf5b28ab668795a4924c9d517321` | `app/skripte/data/hrv-components/poglavlje28.jsx`, `app/skripte/data/eng/{visa/poglavlje17,niza/poglavlje10}.js` | implementirano, neprovjereno · predaja `a4aa056441533a6df3f4367be569a70dfb34f13a`, sastav `920a21948c91cef727ff4b1c3966bacbf1f39fe0` |

Izvori za ispravke su [predaje V1](PREDAJE_V1.md), [bodovanje](BODOVANJE_I_PRILOZI_V1.md) i [ishodi](ISHODI_I_IZVORI_V1.md). Rade samo pisci. Nema izvršavanja migracija, završnih provjera, pusha ili deploya.

U MIG-01 preimenovan je samo postojeći SQL pokušaja uz istovjetne bajtove. Prije primjene na postojećoj bazi utvrditi stvarni sadržaj ranije korištene verzije `20260922000000`, prisutnost `20260922000001`, `20260922010000` i alternativne `20260923052035` te usporediti očekivane objekte i politike. U HRV-01 proširen je raspon na točno šest zastarjelih statičkih objašnjenja distraktora. Isti modul i pisac održavaju oba potrošača ključa.

Sastav MIG-01 koristi zaseban commit vlasništva `1e14b54583f8faa6236d7e4216162c69d4401cc0`. Zaključani slijed ima 44 datoteke s jedinstvenim verzijama. U HRV-01 očuvani su identifikatori i redoslijed ponuđenih odgovora, uz tekstualni ekvivalent podcrtavanja kod 31 i prikaz skraćenih definicija kao opcija kod 55. Stari rezultati nisu preračunani.

Nastavak navigacije i biologije dodijeljen je izvornim piscima `prava` i `katalog` na kopijama `05-navigacija` i `03-bio-pokusaj`. Na laptopu je ARHIVA-RESUME ponovno pokrenuo postojeći red s UTF-8 zapisnikom nakon greške Windows kodiranja. PID `17352`, novi dnevnik `ispitna-arhiva/sluzbeni-izvori/lokalno-resume.stdout.log`. Pri predaji 458 od 2198 stavaka i prazan novi stderr. Bez ponovnog slanja na Drive.

Predaje biologije i navigacije preuzeo je `sastav` za zasebne integracijske commitove iz vrha `920a21948c91cef727ff4b1c3966bacbf1f39fe0`. Biologija koristi autorizirani GET bez ključa i potvrdu upisa prije prikaza rezultata. Trajni zapis za `server` treba jedinstven `(user_id, attempt_id)`, identitet izvornog sadržaja i bodovanja, otisak kanonske predaje, stanje kvote i nepromjenjiv rezultat, povezane s jednim retkom napretka u transakciji. Navigacija izlaže `/admin` postojećoj ulozi, čuva roditeljski poslužiteljski signal i koristi `/discere` kao normalni izbor predmeta. Povratak kupnje za Atlas, AI profesora i tjedni pregled ostaje ovisnost naplate.

Predaje su uvezene zasebno, prvo biologija `2154a8238234b44aec23528f089bb844da36201f`, potom navigacija `83fce47c7f115fe3820a75b047d6522a8cc4f6e3`. Opaženo je čisto radno stablo na drugom commitu. Funkcionalne provjere i migracije još nisu pokretane.
