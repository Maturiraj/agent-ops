# Pripremljene predaje za V1

Stanje 19. studenoga 2026. Ove predaje pripremaju podatke i opseg za lokalnu implementaciju. Aplikacijske izmjene još nisu preuzete.

## 1. Ispravci Hrvatskog i Engleskog

**Hrvatski, prvi rok 2024./2025., `2025_ljeto`.** Na istoj reviziji službenog ispita uspoređeni su redoslijed i sadržaj ponuđenih odgovora. Svih šest razlika pripada lokalnom ključu. Ključ se ispravlja na razini te inačice, a ostali rokovi zadržavaju svoje odgovore. [Dokazi i PDF stranice](BODOVANJE_I_PRILOZI_V1.md) · [Službeni rok](https://www.ncvvo.hr/drzavna-matura-2024-2025-prvi-rok/)

| Zadatak | Lokalno | Službeni ključ |
|---:|:---:|:---:|
| 2 | A | C |
| 21 | C | A |
| 31 | D | C |
| 44 | A | D |
| 51 | D | A |
| 55 | C | B |

Vlasnik ispitnih podataka `ispiti` provjerava novu kombinaciju odgovora i razrade za tih šest čestica prije predaje. Za #31 vjerno prenijeti podcrtavanje iz izvora, a za #55 pregledati skraćeni lokalni prikaz definicija. Povijesnim pokušajima zadržati izvornu reviziju i spremljene rezultate dok se ne dogovori postupak ponovnog bodovanja. [Lokalni ispitni zapis](../ispiti/app/discere/hrvatski/simulator/data/exams/exam2025.js)

**Skripte.** Vlasnik `skripte` usklađuje istaknuto pravilo, primjer, kviz i povratnu informaciju u Hrvatskom h28 na 200–250 riječi te u Engleskom A P17 na slušanje svakoga teksta dvaput u ispitnom formatu. Vježbe za dodatno slušanje jasno označiti. Na Engleskom B P10 odvojiti službenu poruku 80–100 riječi od dodatne vježbe. [Dokazi i izvori](ISHODI_I_IZVORI_V1.md) · [Hrvatski h28](../app/app/skripte/data/hrv-components/poglavlje28.jsx) · [Engleski A P17](../app/app/skripte/data/eng/visa/poglavlje17.js) · [Engleski B P10](../app/app/skripte/data/eng/niza/poglavlje10.js)

## 2. Biologija · prvi referentni kandidat

| Polje | Vrijednost |
|---|---|
| Predmet, razina, rok | `bio / single / 2026_ljeto`, prvi rok 2025./2026. |
| Službeni paket | [Biologija, prvi rok 2025./2026.](https://www.ncvvo.hr/wp-content/uploads/2026/06/BIOLOGIJA_1_ROK_2025_2026.zip) |
| SHA-256 preuzetog paketa | `ee284a4fa77a1675c2b7fe5b1c8c111a206b484765c6f833ecc3a9e50806e8ef`. Dnevnik preuzimanja i manifest podudaraju se. |
| Oblik | 48 glavnih zadataka, od čega 35 zatvorenih i 13 otvorenih. Maksimalno 70 bodova, po 35 u svakom dijelu. Trajanje 150 min. |
| Javni identitet | `revision` dolazi iz paketa, `contentVersion` je `source-review-v6-tables`. Indeks čuva naslijeđeni `level: null`, a potrošač ga normalizira u `single`. |
| Dopuštenje objave | Kandidat za QA. Manifest bilježi besplatnu pripremu i otvoreno pravo za plaćenu uporabu. Sposobnosti za javnu objavu još su isključene. |
| Otvoreni zadaci | Zadržati izvorne oznake i pojedinačne bodove. Predati rubriku i relevantne primjere. Semantičke varijante potvrđuje urednik. |
| Prilozi i lekcije | Evidencija obuhvaća 20 izvorno vezanih izrezaka. Za svih 11 tema odredište je prazno dok se stvarno poglavlje ne objavi. |

Izvorna revizija je prikladna za nastavak QA toka iz naloga 3. Prije objave još treba dovršiti uredničku provjeru otvorenih odgovora, provjeru medija i prava te dosegnuti prag potvrđenih ispita iz glavnog plana. [Integrirani manifest](../.worktrees/v1-integracija/content/discere/bio/source-manifest.json) · [Evidencija izvornog pregleda](../.worktrees/v1-integracija/content/discere/bio/qa/2026_ljeto.json) · [Glavni plan](GLAVNI_PLAN.md)

## 3. Kalendar mature 2027.

[MATURA_2027_TERMINI.json](MATURA_2027_TERMINI.json) sadrži 80 ispitnih termina, po 40 u svakom roku, za 28 predmeta. Svaki termin sadrži lokalni datum i vrijeme, razinu ili cjelinu gdje su navedeni, trajanje po segmentima i referencu na odgovarajući službeni PDF. Rokovi prijave, prigovora i objave rezultata čuvaju datum bez dodanog sata. Provjereni su jedinstveni identifikatori i podudaranje zbroja minuta s terminom.

Vlasnik `termini` preuzima podatke za prikaz. Prijemni i kalkulator čitaju svoje zasebne uvjete po akademskoj godini. Pilot šest studija prikazuje posljednju potvrđenu godinu, a najava prijava za Veterinarsku medicinu na engleskom za 2027./2028. nema potvrđen dan, kvotu ili ponder. [Izvori rokova i pilot upisa](ROKOVI_I_UPISI_2027.md)
