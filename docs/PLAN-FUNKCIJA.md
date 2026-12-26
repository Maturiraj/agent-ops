# Plan funkcija aplikacije

Stanje: **odobren** 26. 12. 2026., zajedno s četiri odluke na dnu. Razrada svih 53 funkcija, sve njezine ideje i 16 odluka **prihvaćeni su u cijelosti** istog dana. Izrađuje se sve, ali tek nakon ispita i skripti (vidi [Redoslijed](#redoslijed)). Temelji se na pregledu koda 21 modula 26. 12. 2026. (glavne grane). Izgleda ovdje namjerno nema: dolazi na kraju, za sve odjednom.

Kako čitati: **provjereno** znači da je nalaz potvrđen u kodu drugim čitanjem. **Prema pregledu** znači da ga prije izrade treba potvrditi autor zadatka. Veličina: S do pola dana, M jedan do dva dana, L više dana rada jedne sesije. Sigurnosne pojedinosti ne pišu se u javni repozitorij.

## Ukratko

1. Početni ekrani skripti i ispita postoje, ali su samo popis predmeta. Učenik ne vidi gdje je stao ni što je riješio.
2. Napredak je razasut: dio na računu, dio samo u pregledniku. Zato se brojke na raznim ekranima ne slažu. **To je prvi veliki posao, jer o njemu ovise početni ekrani, plan učenja, ploča i roditelji.**
3. Nekoliko funkcija obećava nešto što ne radi. Takve se popravljaju ili uklanjaju prije lansiranja.
4. Dio popravaka već čeka u otvorenim PR-ovima. Ne radimo ih ponovno.

## Razrada po funkcijama (odobreno)

Za svaku od 53 funkcije piše cilj za učenika, tijek korak po korak, dvije do četiri ideje, što dobiva koji plan i kad je gotova.

| Područje | Dokument |
|---|---|
| Skripte i učenje | [1-skripte.md](funkcije/1-skripte.md) |
| Ispiti i vježbanje | [2-ispiti.md](funkcije/2-ispiti.md) |
| Napredak, plan učenja i igra | [3-napredak-plan-igra.md](funkcije/3-napredak-plan-igra.md) |
| Upisi, prijemni i termini | [4-upisi.md](funkcije/4-upisi.md) |
| Račun, roditelji, naplata i AI | [5-racun-roditelji-ai.md](funkcije/5-racun-roditelji-ai.md) |

### Pet ideja na kojima stoji cijela aplikacija

1. **Povrat bodova.** Ispit pokaže gdje su bodovi izgubljeni, otvori točan dio skripte, provjeri razumijevanje i vrati učenika na isti zadatak. Svi moduli govore o bodovima, ne o postocima.
2. **Odluka do 15. veljače 2027.** Do tada traje prijava ispita ljetnog roka. Učenik na jednom mjestu vidi koje studije mu izbor predmeta i razine zatvara i koju razinu realno može položiti.
3. **Sačuvani rokovi.** Skripta, igra, pretraga i AI ne pokazuju zadatke iz roka koji učenik još nije riješio. Najnoviji rok čuva se za generalnu probu.
4. **Jedno ponavljanje.** Pogreška iz ispita, skripte ili igre ide u isti popis, prema datumu ispita. Prvo dolazi ono u što je učenik bio siguran, a pogriješio je.
5. **Pošteno „ne znam”.** Neprovjerena tema, neocijenjen esej i procjena upisa uvijek su označeni. Aplikacija nikad ne prikazuje lažnu sigurnost.

### Što se izostavlja ili spaja

- /pro i /pretplata u jednu stranicu, a tri stranice roditeljskog portala u jednu
- četiri oblika vježbanja u jedan
- medicinar i prijemni u „Moj cilj”
- bodovi, razine i niz dana u kontrolnom popisu te ručni upis sati i raspoloženja

### Odluke o funkcijama (odobreno 26. 12. 2026.)

| # | Pitanje | Odluka |
|---|---|---|
| 1 | Koji ispit dobiva gost? Prije je bio odobren najnoviji ljetni rok. | Prethodni ljetni rok, da najnoviji ostane za generalnu probu. |
| 2 | Teče li vrijeme nakon izlaska iz ispita? | Da, isto u svim predmetima. |
| 3 | Prikazuje li se ocjena dok esej nije ocijenjen? | Ne, nego osvojeni bodovi i mogući raspon. |
| 4 | Je li ispit koji je gost već riješio na računu službeni? | Ne, vodi se kao vježba. |
| 5 | Što od pogrešaka ostaje besplatno? | Službeni odgovor, točno ili netočno i drugi pokušaj. Objašnjenja i popravni krug su Standard. |
| 6 | Što od plana učenja dobiva besplatan račun? | Tekući tjedan. Cijeli plan i prilagodba uz Standard. |
| 7 | Niz dana ili tjedni ritam? | Tjedni ritam koji učenik sam odabere. |
| 8 | Što s atlasom, bilješkama i kvizovima u skripti? | Atlas spojiti s formulama, sve troje svim računima. |
| 9 | Kojim redom dolaze formule studija? Potvrđeno ih je 27 od 333. | Prvo 30 najtraženijih studija. |
| 10 | Medicinar i zadaci za prijemne? | Početi s Medicinom Zagreb i autorskim zadacima. Prošli službeni zadaci samo uz dopuštenje fakulteta. |
| 11 | Što se u upisima sprema po planu? | Jedan cilj besplatno, popis i „što ako” u Standardu, usporedbe i varijante u Pro. |
| 12 | Koliko djece u obitelji dobiva AI iz jednog Pro plana? | Jedno odabrano dijete. |
| 13 | Što kad naplata ne uspije? | Pristup ostaje sedam dana uz dvije poruke, zatim račun postaje besplatan, a rad ostaje. |
| 14 | Smije li se učiti prije potvrde e-pošte? | Da, u opsegu gosta. |
| 15 | Uvodni ekran? | Zamijeniti ga jednim ispitnim pitanjem. Gost pritom vidi je li odgovorio točno. |
| 16 | Podsjetnici na učenje? | Samo kad ih učenik uključi, najviše jednom dnevno. |

## Početni ekran skripti

**Danas (provjereno):** naslov i popis objavljenih predmeta. Vidi se šest predmeta, jer se skripta bez vlastite datoteke za prijavu namjerno ne prikazuje.

**Treba prikazivati, ovim redom:**

| Dio | Gost | Učenik s računom |
|---|---|---|
| Nastavi | nema | zadnje otvoreno poglavlje i mjesto u njemu, jedan dodir |
| Moji predmeti | svi predmeti | predmeti koje je odabrao, zatim ostali |
| Predmet | broj poglavlja i oznaka da je prvo otvoreno | pročitano, npr. 4 od 15, i što je sljedeće |
| Pretraga | po naslovima i temama | isto, s dodatkom prijelaza na poglavlje |
| Predmet u izradi | ne prikazuje se | ne prikazuje se |

**Popis poglavlja predmeta:** pročitano, započeto ili novo; tema i približno trajanje; veza na ispitna pitanja iz te teme kad podaci budu povezani s ishodima.

## Početni ekran ispita (Discere)

**Danas (provjereno):** popis predmeta, a rečenica o aktivnim predmetima upisana je ručno. **Prema pregledu:** nema zadnjeg rezultata, nastavka ni statistike; dio tog koda postoji, ali nije spojen.

**Treba prikazivati, ovim redom:**

| Dio | Gost | Besplatan račun | Standard i Pro |
|---|---|---|---|
| Nastavi započeti ispit | nema | da, s preostalim vremenom | da |
| Zadnji rezultat | nema | ocjena, bodovi i datum | isto, uz promjenu od prošlog |
| Predmeti | jedan otvoren ispit po predmetu | svi službeni ispiti | svi službeni ispiti |
| Što vježbati | nema | poziv na vježbu, prva tri pitanja | najslabije teme i jedan gumb za vježbu |

**Stranica predmeta:** rokovi po godinama i razini; za svaki rok novo, započeto ili riješeno s ocjenom; trajanje i dijelovi iz službenih podataka. Popis predmeta i rokova čita se iz podataka, ništa se ne upisuje ručno.

**Nakon predaje:** rezultat po dijelovima, a uz svaku slabu temu izravan prijelaz na poglavlje skripte. Danas gumbi za skriptu i kalkulator u matematici ne rade ništa (provjereno).

## Funkcije po područjima

### Skripte

| Što | Stanje | Poboljšanje | Vel. |
|---|---|---|---|
| Oznaka „Svladano” u vježbama hrvatskog | provjereno: nestaje kad učenik nastavi pisati | sačuvati oznaku pri svakom spremanju | S |
| Ponuda ulomka u PDF-u na stranici hrvatskog | provjereno: traži e-poštu, a ne šalje ništa | ukloniti | S |
| Stare cijene na stranici hrvatskog | provjereno | spojiti skripte#93 nakon provjere | S |
| Napredak čitanja | provjereno: nijedno poglavlje ne sprema napredak na račun, ni viša matematika | jedan zapis napretka za sva poglavlja | M |
| Kratki kvizovi | prema pregledu: rezultat se ne sprema | spremiti rezultat po poglavlju | S |
| Bilješke i označavanje | prema pregledu: ne postoje | nakon lansiranja | M |
| Stari preglednik hrvatskog (oko 3900 redaka) | prema pregledu: ne koristi se | potvrditi i obrisati | S |

### Ispiti

| Što | Stanje | Poboljšanje | Vel. |
|---|---|---|---|
| Hrvatski | bodovanje na poslužitelju u doradi nakon pregleda | dovršiti ispiti#18 | M |
| Matematika | nije na zajedničkim ispitnim rutama | dovršiti ispiti#22 | L |
| Početak i trajanje ispita | svaki predmet ima svoje rješenje | jedno zajedničko rješenje na poslužitelju | M |
| Usporedba s drugima | prema pregledu: ne radi ni u jednom od četiri simulatora | jedan izračun iz službenih prvih predaja, od deset rezultata naviše | M |
| Vježbanje | prema pregledu: neuspjelo spremanje se ne ponavlja | ponoviti slanje i javiti učeniku | S |

### Ploča, plan učenja i kontrolni popis

| Što | Stanje | Poboljšanje | Vel. |
|---|---|---|---|
| Spremanje novog plana | provjereno: stari se gasi prije nego što je novi spremljen, pa kvar može ostaviti učenika bez plana | sve u jednom koraku na poslužitelju | M |
| Sati u planu | provjereno: s 10 sati tjedno i tri ili više predmeta običan tjedan dobije oko 3 sata i samo jedan predmet | rasporediti sve odabrane sate na predmete | M |
| Plan bez tjedana | provjereno: ploča piše „Sve tjedne odradio. Bravo!” | ponuditi izradu plana | S |
| Prilagodba tempa | prema pregledu: ponavlja se pri svakom označenom tjednu | prilagoditi jednom i pokazati što se promijenilo | M |
| Primjeri brojki za besplatne račune | prema pregledu: izmišljene brojke iza zamućenja | jasno označen primjer ili prazno stanje | S |
| Niz dana | prema pregledu: tri različita izračuna | jedan izračun iz zajedničkog napretka | S |
| Odabrani predmeti | ploča, plan i popis nemaju isti odabir | dashboard#5, plan-ucenja#9 i checklist#6, zajedno | S |
| Dnevni pojmovi | provjereno: nigdje se ne prikazuju | ukloniti iz lansiranja | S |

### Igra

| Što | Stanje | Poboljšanje | Vel. |
|---|---|---|---|
| Predmeti | samo hrvatski | game#4 i #6, tek kad su pitanja provjerena u bazi | M |
| Jedna besplatna runda dnevno | nije u glavnoj grani | game#5 | S |
| Provjera odgovora | drukčija nego u ispitima | isti način kao u ispitima | M |
| Prekid veze | provjereno: poruka kaže da je pokušaj sačuvan, a ništa ga poslije ne šalje | poslati pri sljedećem otvaranju | S |

### Kalkulator, prijemni i medicinar

| Što | Stanje | Poboljšanje | Vel. |
|---|---|---|---|
| Usporedba studija | provjereno: svi mogu tri | Standard dva, Pro četiri | S |
| Pragovi | provjereno: iz 2025. | kalkulator#6, #7, #8 i prijemni#11; uvijek pisati godinu praga | M |
| Najmanji bodovi po dijelu prijemnog (MEF) | provjereno: upozorenje postoji samo kad se upišu dijelovi | uz ukupni postotak tražiti i dijelove | S |
| Spremnost u medicinaru | provjereno: računa i simulator kojeg nema, pa je najviše 70 % | računati samo ono što postoji | S |
| Atlas za Pro | rješenje starije od pravila o planovima | uskladiti s pravilima o planovima | M |
| Termini i formule | rade | termine prije lansiranja usporediti sa službenim kalendarom | S |

### Račun, obitelj i naplata

| Što | Stanje | Poboljšanje | Vel. |
|---|---|---|---|
| Cijene na naslovnici i uvodnom ekranu | provjereno: 9,99 i 19,99 €, a Standardu se pripisuje AI | naslovnica#9 do #13 i preloader#6, #9; jedan izvor cijena | S |
| Izvoz i brisanje računa, promjena uloge, ukidanje uvida | nije u glavnoj grani | racuni#6 do #9 | S |
| Povezivanje roditelja | poziv poveznicom postoji; provjereno: za poziv e-poštom učenik nema gdje odgovoriti | ostaviti samo poveznicu i ukloniti drugi put | M |
| Promjena plana | prema pregledu: nema gumba | gumb koji otvara Stripeov portal | M |
| Neuspjela naplata | prema pregledu: korisnik ne dobije poruku | poslati poruku prije gašenja pristupa | S |

### AI profesor, obavijesti i administracija

| Što | Stanje | Poboljšanje | Vel. |
|---|---|---|---|
| Mjesečni AI iznos | provjereno: neuspjeli poziv ostavlja iznos zauzetim | osloboditi ga nakon jednog dana | S |
| Hrvatska slova u odgovoru | provjereno: slovo se može pokvariti na prijelazu dijelova | ispravno spajanje dijelova | S |
| Povijest razgovora | prema pregledu: nestaje nakon osvježavanja | spremati na račun, uz brisanje | M |
| Znanje o predmetu | prema pregledu: ne koristi gradivo | odgovarati iz kataloga i skripte s navedenim izvorom (ai-profesor#12) | L |
| AI u ispitima | dopušten i Standardu | ispiti#9 | S |
| Osam AI agenata | prema pregledu: ne rade i ne prikazuju se | izostaviti iz lansiranja | S |
| Sažetak e-poštom i brza poruka | provjereno: javljaju uspjeh, a ništa ne spremaju | ukloniti | S |
| Tjedna poruka | prema pregledu: obuhvaća najviše prvih 1000 korisnika | slati u dijelovima | M |
| Uređivanje pragova | prema pregledu: ostaje u pregledniku administratora | spremati u bazu s poviješću izmjena | M |

#### Manji trošak AI profesora

Odobreno 26. 12. 2026., izrađuje se kad na red dođe AI.

1. **Gotova objašnjenja uz zadatke.** Učenik prvo dobiva pregledano objašnjenje, bez poziva AI-ja.
2. **Samo potreban odlomak.** Modelu se šalje odlomak skripte koji odgovara na pitanje, a ne cijelo poglavlje.
3. **Predmemoriranje.** Stalne upute i kontekst šalju se tako da se ponovno čitanje naplaćuje po nižoj cijeni. Prije uključivanja izmjeri se isplati li se.

Ne koristi se odgovor spremljen za slično pitanje, ni alat koji izbacuje riječi iz upita: jedan broj ili „nije” mijenja točan odgovor. Zadaci i odgovori ostaju na hrvatskom.

## Redoslijed

Odluka vlasnika 26. 12. 2026.: izrađuje se cijeli plan, ali prvo mora raditi ono osnovno. Ispiti i skripte imaju prednost, a ostale funkcije dolaze nakon njih.

| Korak | Sadržaj | Počinje kad |
|---|---|---|
| **1. Podaci** | pitanja, odgovori i ključevi svih predmeta | u tijeku |
| **2. Ispiti i skripte** | svi predmeti rade od početka do kraja: rješavanje, bodovanje, rezultat, čitanje i vježbe, uz zajednički zapis napretka koji im treba | podaci predmeta su provjereni |
| **3. Osnovno bez kvarova** | mali kvarovi, lažna obećanja i već napravljeni PR-ovi, po skupinama | ispiti i skripte rade |
| **4. Funkcije iz razrade** | početni ekrani, ponavljanje, povrat bodova, plan učenja, upisi, igra, roditelji i račun | korak 3 je gotov |
| **5. AI** | iznos, povijest, odgovori iz gradiva s izvorom | skripte su gotove i trošak je odobren |
| **6. Izgled** | cijela aplikacija odjednom | sve iznad |

- Do koraka 3 ne otvara se novi posao na funkcijama. Popravci napravljeni 26. 12. čekaju kao nacrti PR-ova.
- Usporedno se smije raditi samo ono što ne usporava ispite i skripte i ne troši puno tokena.
- Sastavni dijelovi ispita i skripti iz razrade, npr. spremanje odgovora i kviza, rade se u koraku 2, da se isti kod ne mijenja dvaput.
- Pomoć pri izboru predmeta i razine korisna je do 15. 2. 2027., kad završava prijava mature. Ako korak 2 dotad nije gotov, vlasnik odlučuje radi li se ranije.
- Spajanje, objava, naplata i AI trošak i dalje traže zasebno odobrenje.

Za svaki korak vrijedi: jedan autor po modulu, neovisan pregled za prava, naplatu i osobne podatke, provjera na 375 i 1280 px te na računu bez plana, Standard i Pro.

**Štednja:** traženje i popisi idu na manji model, a svaki se nalaz potvrđuje u kodu prije izrade. U ovom su pregledu dva od važnijih nalaza bila netočna ili zastarjela, pa izrada izravno iz takvog popisa nije dopuštena.

## Odobrene odluke

| Pitanje | Odluka |
|---|---|
| Osam AI agenata | izostaviti, ostaje jedan AI profesor |
| Dnevni pojmovi | izostaviti, ne prikazuju se nigdje |
| Roditeljski portal | osnovni uvid besplatno, a tjedni izvještaji uz Pro |
| AI objašnjenje uz pitanje | brojati ga u 150 poruka mjesečno |
