# Maturiraj: pravila i način rada

Jedno mjesto za pravila koja trenutačno vrijede. Svaka sesija čita ovu stranicu prije rada. Ako se dva dokumenta razlikuju, vrijedi noviji redak u tablici odluka, a stari se dokument ispravlja.

## Što se sada radi

**Samo podaci o ispitima** (od 26. 12. 2026.). Skripte, izgled, logika i kod stoje dok vlasnik ne kaže drukčije.

Redoslijed: podaci → zajednički temelj → analiza predmeta → nacrt i izgled s vlasnikom → ogled → izrada → pregled nastavnika → objava.

Ostale funkcije aplikacije ([plan](docs/PLAN-FUNKCIJA.md)) rade se tek kad ispiti i skripte rade.

## Glavno načelo

**Svaki predmet je aplikacija za sebe.** Skripta i ispit svakog predmeta imaju vlastitu logiku, dijelove, vježbe i izgled, prema gradivu i stvarnoj maturi iz tog predmeta. Predmeti ne smiju izgledati kao isti predložak u drugoj boji.

| Vlastito za svaki predmet | Jednako svugdje, učenik to ne primjećuje |
|---|---|
| izgled, boje i raspored | prijava i račun |
| tok lekcije i vrste vježbi | spremanje napretka |
| alati, crteži i simulacije | pravo pristupa i naplata |
| tijek ispita i vrste zadataka | zaštita rješenja na poslužitelju |
| način ponavljanja i prikaz rezultata | prijava pogreške |

Hrvatski, matematika i engleski uzor su za kvalitetu i opseg funkcija, ne predložak koji se kopira.

## Dokumenti

| Dokument | Sadržaj |
|---|---|
| [Workflow predmeta](docs/WORKFLOW.md) | koraci, dokazi, odobrenja i gdje se što sprema |
| [Zajednički temelj](docs/ZAJEDNICKI-TEMELJ.md) | što se dogovara jednom, prije prvog predmeta |
| [Dogovor za šest tema](docs/DOGOVOR-ZAPISI.md) | zapis ispita i poglavlja, bodovanje, napredak, prijava predmeta i kvizovi, odobreno |
| [Što arhitektura još treba](docs/ARHITEKTURA.md) | popis rupa i redoslijed, prijedlog |
| [Stanje rada](docs/STANJE-RADA.md) | svi otvoreni PR-ovi i grane, da se ništa ne izgubi |
| [Kartice predmeta](predmeti/README.md) | način rada, posebni koraci i stanje za svih 28 predmeta |
| [Pravila za skripte i ispite](docs/PRAVILA-SKRIPTE-I-ISPITI.md) | izvori, sadržaj poglavlja, provjere, štednja tokena |
| [Što je zajedničko, a što vlastito](docs/ZAJEDNICKO-I-VLASTITO.md) | granica između aplikacije i predmeta, prijedlozi po predmetu |
| [Plan po predmetima](docs/PLAN-PO-PREDMETIMA.md) | koraci, podjela posla i predložak analize |
| [Otvoreni uvjeti](docs/OTVORENI-UVJETI.md) | što se smije uključiti i kada |
| [Plan funkcija](docs/PLAN-FUNKCIJA.md) | što svaka funkcija danas radi, redoslijed i razrada 53 funkcije |
| [Nove ideje](docs/PLAN-NOVE-IDEJE.md) | odobrene ideje za kasnije |
| [Game Mode](game-mode/PLAN-IGARA.md) | plan igara |

## Odluke vlasnika

Najnovija je na vrhu. Nova odluka dobiva redak isti dan, a zamijenjena se označava i ne briše.

| Datum | Odluka | Zamjenjuje |
|---|---|---|
| 27. 12. 2026. | Ispiti se dovršavaju jedan po jedan, prvo 2024.–2026. za sve predmete, a stariji poslije. Svaki ispit dobiva jednu završnu provjeru svih zadataka uz knjižicu. Rade četiri sesije: upis, crteži, provjera i skripte. Počinje se probom na tri ispita. [Pravila](docs/PRAVILA-SKRIPTE-I-ISPITI.md#ispit-po-ispit) | rad po vrsti posla kroz sve ispite 2020.–2026.; prvo precrtati sve crteže |
| 27. 12. 2026. | Crtež koji ne uspije iz dva pokušaja privremeno ostaje izvorna slika i ide na popis za kasnije crtanje, da ne zadržava ispit. [Pravila](docs/PRAVILA-CRTEZA.md) | dopunjuje pravila crtanja |
| 26. 12. 2026. | Karte ostaju cijele izvorne slike iz knjižice, zajedno s natpisima i legendom, na bijeloj podlozi i u tamnoj temi. Sitni natpisi čitaju se povećanjem na dodir. [Pravila](docs/PRAVILA-CRTEZA.md) | odluku istog dana da natpise na kartama crtamo mi |
| 26. 12. 2026. | Kod karata podloga ostaje izvorna slika iz knjižice. Natpise, brojeve, strelice i legendu crtamo mi. [Pravila](docs/PRAVILA-CRTEZA.md) | precrtavanje karata u cijelosti; **zamijenjeno** odlukom iznad |
| 26. 12. 2026. | Srpski iz ljetnog roka 2020. boduje se od 81 boda, uz napomenu da je službeni najveći broj 85 i da su četiri zadatka poništena. Iznimka vrijedi samo za taj ispit, jer službeno pravilo za taj slučaj ne postoji. | iznimka od pravila da zbroj mora biti jednak službenom |
| 26. 12. 2026. | Odobren je raspored za kratki odgovor, zadatak s postupkom, crtanje i pisane sastave, i ugrađuje se u sve ogledne ispite. [Pravila](docs/PRAVILA-SKRIPTE-I-ISPITI.md) | |
| 26. 12. 2026. | U realističnim sjenčanim ilustracijama, npr. organima i životinjama, sjenčani dio ostaje izvorna slika iz knjižice. Slova, brojeve, nazive i strelice crtamo mi. [Pravila](docs/PRAVILA-CRTEZA.md) | dopunjuje odluku o izvornim slikama |
| 26. 12. 2026. | Pitanja, ponude i službeni odgovori prikazuju se točno kako su napisani u službenoj knjižici i ključu. To vrijedi i za razlomke, korijene, eksponente i ostale formule. [Pravila](docs/PRAVILA-SKRIPTE-I-ISPITI.md) | – |
| 26. 12. 2026. | Skripta prepoznaje sve vrste zadataka u svim predmetima i godinama. Nepoznata vrsta ide na popis i ne svrstava se u najsličniju. | – |
| 26. 12. 2026. | Prvo se precrtavaju svi crteži 2020.–2026. Dijelovi za dodir označavaju se nakon toga, predmet po predmet i samo gdje pomažu učenju. [Pravila crtanja](docs/PRAVILA-CRTEZA.md#interaktivnost) | – |
| 26. 12. 2026. | Odobren je izgled precrtanih crteža i izrada svih crteža iz ispita 2020.–2026., samo u privatni repozitorij. Fotografije, umjetnička djela, povijesni izvori i karikature ostaju izvorne slike, a tablice se slažu kao tablice. [Pravila crtanja](docs/PRAVILA-CRTEZA.md) | – |
| 26. 12. 2026. | Interaktivni dijelovi izrađuju se jednom, kao zajedničke komponente za ispite i skripte. Prvo crtež i graf s klizačima, samo kao nacrti PR-ova. [Plan](docs/PLAN-INTERAKTIVNO.md) | – |
| 26. 12. 2026. | Crteži u ispitima i skriptama su interaktivni: dodir, povećanje, pomicanje i okretanje. Boje su iste u svim predmetima. [Pravila crtanja](docs/PRAVILA-CRTEZA.md#boje) | – |
| 26. 12. 2026. | Crteže iz službenog PDF-a precrtava skripta, identično izvorniku. Ništa se ne crta slobodno. [Pravila crtanja](docs/PRAVILA-CRTEZA.md) | ručno crtanje prema izrezu |
| 26. 12. 2026. | Crteži iz matematičkog simulatora uzor su za crteže u svim predmetima. [Pravila crtanja](docs/PRAVILA-CRTEZA.md) | – |
| 26. 12. 2026. | Svaki zadatak ima cijeli tekst, sve priloge i bodove. Tablice, grafove, sheme, geometriju i formule sami crtamo; izvorna slika ostaje samo za fotografije, umjetnička djela, povijesne izvore i karikature. [Pravilo](docs/PRAVILA-SKRIPTE-I-ISPITI.md#b-prihvaćene-dopune) | prikaz starijih zadataka kao slike (26. 12.) |
| 26. 12. 2026. | Odgovori i bodovi strogo se provjeravaju za sve godine. Tekst zadataka prvo se dovršava za 2020.–2026., a u starijim ispitima s lošim tekstom prikazuje se slika zadatka (**slika zadatka zamijenjena istoga dana**). | dotjerivanje teksta za sve rokove odjednom |
| 26. 12. 2026. | Jedna sesija izrađuje jedanaest skripti za ishode, pokrivenost, poglavlja, objašnjenja, slike i snimke, bez spajanja. [Plan skripti](docs/PLAN-SKRIPTI.md) | početak alata tek uz izradu predmeta |
| 26. 12. 2026. | Službeni izvornici čuvaju se kao obične datoteke u zasebnim privatnim repozitorijima. Ništa se iz njih ne prenosi u javne bez odluke vlasnika. | samo poveznicu i otisak (Workflow) |
| 26. 12. 2026. | Očita pogreška u službenom ključu: službena vrijednost ostaje sačuvana i prikazana uz napomenu, a priznati odgovor određuje vlasnik za svaki takav zadatak. | — |
| 26. 12. 2026. | Dugi razgovor sažima se automatski, a posao ostaje u istoj sesiji. Nova sesija samo za novi zadatak ili neovisnu provjeru. [Pravilo](CLAUDE.md#manje-tokena) | novu sesiju nakon 200 000 tokena (26. 12.) |
| 26. 12. 2026. | Popisi se modelu daju kao tablica, ne kao JSON. Trošak AI profesora smanjuju gotova objašnjenja, slanje samo potrebnog odlomka i predmemoriranje, kad AI dođe na red. [Plan](docs/PLAN-FUNKCIJA.md#manji-trošak-ai-profesora) | |
| 26. 12. 2026. | Kratki odgovor koji se ne podudara s ključem ne dobiva automatski nulu. Učenik vidi službeni odgovor i sam označi je li imao pravo, a taj se bod vodi kao samoprocjena. [Bodovanje](docs/DOGOVOR-ZAPISI.md#2-bodovanje) | puni bod ili nula za kratki odgovor |
| 26. 12. 2026. | Zadnji korak podataka je priprema gotovih ispita u privatnoj bazi: čisti crteži, snimke po zadatku, bodovanje otvorenih odgovora, trajanje i dijelovi te jedna skripta za izvoz. Počinje za predmet kad su mu ključevi provjereni. Aplikacija se pritom ne mijenja. | |
| 26. 12. 2026. | Oznake odgovora iz hrvatskog smiju se iz baze prenijeti u aplikaciju nakon neovisne provjere, kao nacrt PR-a. Tekst pitanja i slike iz baze i dalje se ne prenose. | zabrana prijenosa iz baze, samo za ovaj slučaj |
| 26. 12. 2026. | Prihvaćen je cijeli [plan funkcija](docs/PLAN-FUNKCIJA.md): sve 53 funkcije, sve ideje i svih 16 odluka. Izrađuje se sve, ali tek nakon ispita i skripti. Prvo mora raditi osnovno, uz malu potrošnju tokena. | ispit gosta: prethodni ljetni rok umjesto najnovijeg; početak popravaka malih kvarova |
| 26. 12. 2026. | [Plan funkcija](docs/PLAN-FUNKCIJA.md) je odobren i počinju popravci malih kvarova, bez spajanja. Osam AI agenata i dnevni pojmovi se izostavljaju. Roditelji dobivaju osnovni uvid besplatno, a tjedne izvještaje uz Pro. AI objašnjenje uz pitanje broji se u 150 poruka. | roditeljski portal samo uz Pro |
| 26. 12. 2026. | Usporedno s podacima pregledavaju se funkcije cijele aplikacije i izrađuje plan poboljšanja. Izgled cijele aplikacije radi se tek na kraju. | |
| 26. 12. 2026. | Dogovor za šest zajedničkih tema je odobren. Nakon ispravka službenog ključa bodovi se ponovno računaju i učenik dobiva obavijest. U usporedbu s drugima ulaze samo automatski bodovi. | |
| 26. 12. 2026. | Sve što sesije naprave sprema se na GitHub, i kad nije dovršeno. Povjerljivo ide samo u privatni repozitorij. | |
| 26. 12. 2026. | Workflow predmeta je odobren. | |
| 26. 12. 2026. | Prije izrade svaki predmet ima vlastiti workflow, zajednički dijelovi su usklađeni, a svi podaci su na GitHubu. | |
| 26. 12. 2026. | Zajedničko je ono što se tiče cijele aplikacije, a vlastito sve što se tiče predmeta. | |
| 26. 12. 2026. | Svaki predmet ima vlastitu logiku i izgled skripte i ispita. | jedan kostur po obitelji predmeta |
| 26. 12. 2026. | Zasad se radi samo na podacima o ispitima. | |
| 26. 12. 2026. | Jedna sesija vodi i skriptu i ispit svojeg predmeta. Prva je fizika. | |
| 26. 12. 2026. | Prije pisanja idu arhitektura, podaci i analiza predmeta. | |
| 26. 12. 2026. | Sociologija: 15 poglavlja i priprema za ispit. Obrazovanje, religija i rad ostaju obvezni. | 29 cjelina |
| 26. 12. 2026. | Prvo se rade ispiti. Počinje se pregledom postojećeg hrvatskog ispita, da se ništa ne radi dvaput. [Nalaz](docs/ISPIT-HRVATSKI-PREGLED.md) | |
| 26. 12. 2026. | Hrvatski ispit ostaje, mijenjaju se podaci i bodovanje. Kod za bodovanje hrvatskog na poslužitelju smije se nastaviti, bez spajanja. Ostali kod i dalje stoji. | samo podaci, za taj dio |
| 26. 12. 2026. | Jezici idu redom: hrvatski do kraja, zajednička mehanika, engleski kao provjera, zatim ostali. Strani jezici polaze od engleskog, a materinski i klasični od hrvatskog. Izgled i zadaci ostaju vlastiti. [Raspored](docs/ISPIT-HRVATSKI-PREGLED.md#temelj-za-ostale-jezike) | |
| 26. 12. 2026. | Zajednička mehanika ispita polazi od engleskog, a prikaz pitanja i pisanje od hrvatskog. [Usporedba](docs/USPOREDBA-HRV-ENG.md) | |
| 26. 12. 2026. | Prvi cilj su potpuna pitanja i službeni odgovori za svih 28 predmeta, što prije i što više skriptama. Dok unos traje, na podacima smiju raditi četiri sesije, svaka na svojim predmetima. | najviše dva predmeta istodobno, za unos |
| 26. 12. 2026. | Spaja samo jedna sesija i samo uz vlasnikovo odobrenje. Objava i promjena baze odobravaju se zasebno. | |

## Tko mijenja pravila

Pravilo mijenja samo vlasnik. Upisuje ga orkestrator. Ostale sesije prijedlog šalju orkestratoru, ne mijenjaju dokumente same.
