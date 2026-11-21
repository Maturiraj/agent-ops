# Jezični ispiti i skripte za državnu maturu 2026./2027.

**NCVVO za 2026./2027. objavljuje 12 jezičnih kataloga i 18 ispitnih varijanti po razinama.** Talijanski kao strani jezik i Talijanski jezik i književnost zasebni su predmeti. U usvojenoj V1 jezični dio čine hrvatski i engleski. Tablice u nastavku prikupljaju službene podatke. Poglavlja, sučelja, redoslijed i kriteriji objave radni su prijedlozi za raspravu nakon što se dovrši zbirka izvora po rokovima. [Katalozi NCVVO-a za 2026./2027.](https://www.ncvvo.hr/ispitni-katalozi-za-drzavnu-maturu-2026-2027/)

Stanje izvora 19. studenoga 2026. Aktualni katalozi određuju ishode, strukturu i način vrednovanja. Objavljen je i vremenik obaju rokova. Provedeni ispiti s ključevima za pripremu dolaze iz zaključenih godina, najnovije 2025./2026. Pragove ocjena, ključeve, izvorne snimke i naknadne odluke o priznavanju zadataka za buduće rokove 2026./2027. unosimo nakon službene objave. Autorski model ispita uvijek nosi oznaku „Ogledna vježba“. [Vremenik 2026./2027.](https://www.ncvvo.hr/kalendar-i-vremenik-provedbe-ispita-drzavne-mature-prvi-i-drugi-rok-2026-2027/) · [Prvi rok 2025./2026.](https://www.ncvvo.hr/drzavna-matura-2025-2026-prvi-rok/) · [Drugi rok 2025./2026.](https://www.ncvvo.hr/drzavna-matura-2025-2026-drugi-rok/)

## Kako učenik bira predmet

| Skupina | Predmeti i razine | Što prikazati u izboru |
|---|---|---|
| Hrvatski | Jedinstvena razina | Za gimnazijske obveznike opći obvezni dio čine hrvatski, matematika i strani jezik. Hrvatski ima dva dijela i oba moraju biti položena. Arhivske A/B oznake ostaju uz stvarne povijesne rokove. |
| Moderni strani jezici | Engleski, njemački, francuski, talijanski i španjolski. Svaki ima višu i osnovnu razinu. | Jedan može biti obvezni strani jezik ako je učenik iz njega bio pozitivno ocijenjen najmanje dvije školske godine tijekom srednje škole. Pravilnik za strane jezike predviđa obje razine i u izbornom dijelu. Izbor dodatnog jezika pokazati odvojeno od prijave obveznog. |
| Klasični jezici | Grčki ima jednu razinu. Latinski ima višu i osnovnu inačicu. | Katalozi ih opisuju kao izborne predmete. Učenik obveznik klasične gimnazije može umjesto obveznog stranog jezika izabrati latinski ili grčki. Pravilnik dvije razine latinskog izrijekom veže uz obvezni dio. Za preporuku razine u izbornom dijelu pribaviti aktualnu uputu za prijavu te kategorije. Za vježbu oba službena latinska formata imaju zasebnu oznaku. |
| Jezici nacionalnih manjina | Češki, srpski, mađarski jezik i književnost, talijanski jezik i književnost. Svaki ima jednu razinu. | Za učenike koji se školuju na jeziku i pismu manjine obvezni su hrvatski i jezik na kojem se školuju, a za treći ispit biraju matematiku ili strani jezik. Preostali mogu prijaviti u izbornom dijelu. Učenici školovani na češkom jeziku i pismu te pristupnici koji su se školovali na manjinskom jeziku i pismu mogu birati između općeg i manjinskog modela. |

Odvojiti tri izbora u podacima i sučelju: predmet, razinu i jezik izdanja ispitne knjižice. Primjerice, engleski s uputama na srpskom jest ispit iz engleskog. Kataloge prevedene na talijanski, mađarski i srpski povezati s odgovarajućim predmetom. Obveza ili mogućnost polaganja na manjinskom jeziku ovisi o kategoriji pristupnika. Upis na četverogodišnji ili dulji strukovni/umjetnički program ne čini državnu maturu načinom završavanja te škole. U jednom roku moguće je prijaviti najviše pet izbornih predmeta. Učenik može istražiti sve materijale za učenje. Službenu kombinaciju provjerava pri prijavi. [Pravilnik NN 56/2026, članci 1., 3., 4. i 5.](https://narodne-novine.nn.hr/clanci/sluzbeni/2026_05_56_700.html)

## Što već imamo

| Lokalni ulaz u repozitoriju app | Postojeće ponašanje i odluka za nastavak |
|---|---|
| `app/discere/hrvatski/simulator/` | `page.jsx` otvara `PlanGate` i klijenta. Postoje pregled rokova, prikaz pitanja i odlomaka, esej, lektire i statistika. Preuzeti obrasce iz `components/ExamScreens.jsx`, `QuestionWidgets.jsx` i `essay/EssayScreens.jsx`. Indeks sadrži i stare ključeve poput `2010_ljeto_B`. Za svaki rok sačuvati njegov izvorni format. |
| `app/discere/engleski/simulator/`, `components/engleski-simulator/`, `lib/engleski-simulator/` | Indeks služi odabiru, `examsLoader.js` učitava odabrani ispit preko API-ja uz način rada. Postoje mjerač vremena, nastavak pokušaja, ekran rezultata, teme i pogreške. `examStructure.js` eksplicitno polazi od 2025./2026. i za nepoznatu razinu ima rezervno pravilo za osnovnu. Za staru mješovitu ili nepoznatu razinu tražiti potvrdu formata. `audioBase.js` upućuje na zasebno izdanje `eng-audio-v1` ili konfiguriranu bazu. Valjanost snimke provjerava se po zadatku. |
| `app/skripte/page.js`, `data.js`, `data/index.js`, `wiewers/` | Stranica uvozi iz `./data`. Opći katalog `data.js` za engleski navodi C1/B2, četiri skupine za višu i tri za osnovnu. Istodobno postoji zaseban predmetni sadržaj s 20 poglavlja za višu i 15 za osnovnu te `EngleskiViewer.jsx`. Uskladiti prikaz s objavljenim čitačem i otvaranjem svake lekcije. Za 2026./2027. NCVVO engleskom pridružuje **B2 višoj i A2+ osnovnoj razini**. Hrvatski ima 28 datoteka poglavlja i izravnu rutu `/skripte/hrv/[chapter]`. |

Broj lokalnih datoteka ili kartica ne potvrđuje potpunost. Primjerice, engleski adapter izostavlja prazne blokove pojedinih starih rokova. Prikaz „puni ispit“ treba dokaz za sve cjeline, a za djelomičnu arhivu izlistati dostupne cjeline. Ulaz u V1, prava i kriteriji autorstva proizlaze iz D1, D2, D5 i D6. [Glavni plan](./GLAVNI_PLAN.md) · [Službeni katalog engleskog](https://www.ncvvo.hr/wp-content/uploads/2026/09/ENG-2027.pdf)

## Ispitni formati i izravni izvori

Brojevi označuju 2026./2027. U tablici stranih jezika A označuje višu, B osnovnu razinu. Za A trajanje i bodovi navedeni su redom za čitanje, slušanje i pisanje. Za B prvi vremenski blok dijele čitanje i pisanje, a zadnji pripada slušanju. Brojevi bodova za B navedeni su redom za čitanje, pisanje i slušanje. Slušanje ima približno trajanje prema katalogu. Jedna točno riješena čestica čitanja odnosno slušanja nosi jedan bod. Pisanje je jedan otvoreni zadatak s predmetnom ljestvicom.

| Strani jezik | A · minute / maksimalni bodovi | B · minute / maksimalni bodovi | Službeni katalog s ljestvicama pisanja i ZIP-ovi prvog roka 2025./2026. s knjižicama, ključem i zvukom |
|---|---|---|---|
| Engleski | 70 + 35 + 75 = 180 / 40 + 25 + 20 = 85 | 75 + 30 = 105 / 30 + 10 + 20 = 60 | [Katalog](https://www.ncvvo.hr/wp-content/uploads/2026/09/ENG-2027.pdf) · [A](https://www.ncvvo.hr/wp-content/uploads/2026/06/ENG-A.zip) · [B](https://www.ncvvo.hr/wp-content/uploads/2026/06/ENG-B.zip) |
| Njemački | 70 + 35 + 75 = 180 / 40 + 25 + 20 = 85 | 100 + 30 = 130 / 30 + 10 + 20 = 60 | [Katalog](https://www.ncvvo.hr/wp-content/uploads/2026/09/NJEM-2027.pdf) · [A](https://www.ncvvo.hr/wp-content/uploads/2026/06/Njemacki_visa_razina_1_rok_2025_2026.zip) · [B](https://www.ncvvo.hr/wp-content/uploads/2026/06/Njemacki_osnovna_razina_1_rok_2025_2026.zip) |
| Francuski | 65 + 30 + 55 = 150 / 35 + 25 + 20 = 80 | 75 + 25 = 100 / 30 + 15 + 20 = 65 | [Katalog](https://www.ncvvo.hr/wp-content/uploads/2026/09/FRA-2027.pdf) · [A](https://www.ncvvo.hr/wp-content/uploads/2026/06/Francuski_visa_razina_1_rok_2025_26.zip) · [B](https://www.ncvvo.hr/wp-content/uploads/2026/06/Francuski_osnovna_razina_1_rok_2025_26.zip) |
| Talijanski · strani | 65 + 30 + 55 = 150 / 35 + 25 + 20 = 80 | 75 + 25 = 100 / 30 + 15 + 20 = 65 | [Katalog](https://www.ncvvo.hr/wp-content/uploads/2026/09/TAL-2027.pdf) · [A](https://www.ncvvo.hr/wp-content/uploads/2026/06/Talijanski_visa_razina_1_rok_2025_26.zip) · [B](https://www.ncvvo.hr/wp-content/uploads/2026/06/Talijanski_osnovna_razina_1_rok_2025_26.zip) |
| Španjolski | 65 + 30 + 55 = 150 / 35 + 25 + 20 = 80 | 75 + 25 = 100 / 30 + 15 + 20 = 65 | [Katalog](https://www.ncvvo.hr/wp-content/uploads/2026/09/SPA-2027.pdf) · [A](https://www.ncvvo.hr/wp-content/uploads/2026/06/Spanjolski_visa_razina_1_rok_2025_2026.zip) · [B](https://www.ncvvo.hr/wp-content/uploads/2026/06/Spanjolski_osnovna_razina_1_rok_2025_2026.zip) |

Za svih pet jezika na višoj razini svaka cjelina nosi trećinu konačnog rezultata. Na osnovnoj čitanje nosi 40 %, pisanje 30 %, slušanje 30 %. Računati ostvareni udio posebno prema maksimumu cjeline pa primijeniti ponder. U arhivskim ispitima preuzimati godinu ljestvice, redoslijed snimanja i skup zadataka iz priloženih knjiga. U navedenih deset ZIP-ova pregledana su imena članova: svaki ima knjižice, ključ i MP3-ove. Uparivanje svih čestica i zvučnih segmenata pripada pripremi pojedinog roka.

| Predmet | Potvrđeni format 2026./2027. | Službeni katalog i arhiva prvog roka 2025./2026. s ključem |
|---|---|---|
| Hrvatski | Prvi dio ima 58 zadataka višestrukog izbora (62 boda, završni zadatak ima pet čestica) i jedan sažetak od 200–250 riječi (18 bodova). Drugi dio je interpretacijski školski esej (30). Cjeline traju 100, 80 i 160 min. Ukupno 60 zadataka i 110 bodova. | [Katalog i ljestvice](https://www.ncvvo.hr/wp-content/uploads/2026/09/HRV-2027.pdf) · [Ispit, ključ i obrasci](https://www.ncvvo.hr/wp-content/uploads/2026/06/Hrvatski_1_rok_2025_2026.zip) |
| Latinski | A ima tri cjeline, samostalne zadatke, prozu i stih. Ima 54 zadatka izbora i 16 kratkih odgovora, 70 bodova i 120 min. B ima dvije cjeline, samostalne zadatke i polazni tekst. Ima 40 zadataka izbora i 15 kratkih odgovora, 55 bodova i 100 min. | [Katalog i primjeri bodovanja](https://www.ncvvo.hr/wp-content/uploads/2026/09/LAT-2027.pdf) · [A](https://www.ncvvo.hr/wp-content/uploads/2026/06/Latinski_visa_razina_1_rok_2025_2026.zip) · [B](https://www.ncvvo.hr/wp-content/uploads/2026/06/Latinski_osnovna_razina_1_rok_2025_2026.zip) |
| Grčki | 70 zadataka i 70 bodova u 120 min. Razumijevanje teksta i komunikacija nose 28 bodova, jezična pismenost 21, civilizacija i baština 21. Izbor, kratki odgovor i dopuna. | [Katalog i primjeri bodovanja](https://www.ncvvo.hr/wp-content/uploads/2026/09/GRK-2027.pdf) · [Ispit i ključ](https://www.ncvvo.hr/wp-content/uploads/2026/06/Grcki_1_rok_2025_2026.zip) |
| Češki | 50 zadataka izbora, 40 uz četiri polazna teksta i 10 samostalnih. Test 90 min i 50 bodova. Pisani rad 90 min i 30 bodova. Ukupno 80, omjer 62,5 % i 37,5 %. | [Katalog i ljestvica](https://www.ncvvo.hr/wp-content/uploads/2026/09/CES-2027.pdf) · [Ispit i ključ](https://www.ncvvo.hr/wp-content/uploads/2026/06/CESKI-2026-prvi-rok.zip) |
| Srpski | Književnost i jezik imaju 52 zadatka izbora i 8 kratkih odgovora, 90 min i 60 bodova. Interpretativni ili usporedni esej, najmanje 300 riječi prema zadatku, traje 150 min i nosi 25 bodova. Ukupno 85. | [Katalog i ljestvica](https://www.ncvvo.hr/wp-content/uploads/2026/09/SRP-2027.pdf) · [Ispit i ključ](https://www.ncvvo.hr/wp-content/uploads/2026/06/SRPSKI-2026-prvi-rok.zip) |
| Mađarski jezik i književnost | Test jezika, književnosti i razumijevanja ima skupine od 35 + 10, 10 i 5 zadataka, ukupno 60 bodova u 90 min. Interpretacijski esej od 400–600 riječi traje 180 min i nosi 40 bodova. Ukupno 100. | [Katalog i ljestvica](https://www.ncvvo.hr/wp-content/uploads/2026/09/MAG-2027.pdf) · [Ispit i ključ](https://www.ncvvo.hr/wp-content/uploads/2026/06/MADARSKI-2026-prvi-rok.zip) |
| Talijanski jezik i književnost | Četiri polazna teksta, 45 pitanja izbora i tri cjeline dopunjavanja s ponuđenim odgovorima (15 bodova). Test 100 min i 60 bodova. Pisani rad po izboru, najmanje 300 riječi, 180 min i 40 bodova. Ukupno 100. | [Katalog i ljestvica](https://www.ncvvo.hr/wp-content/uploads/2026/09/ITA-2027.pdf) · [Ispit i ključ](https://www.ncvvo.hr/wp-content/uploads/2026/06/TALIJANSKI-2026-prvi-rok.zip) |

## Što učenik uči i radi za svaki predmet

Sljedeća poglavlja, vježbe i nazivi lekcija urednički su prijedlog. U primjerima strelica povezuje ishod, lekciju i provjerljivu radnju učenika. Predmetni autor pri izradi svakom primjeru pridružuje stvarni ishod s mjestom u katalogu i označuje autorsku vježbu ili stvaran zadatak iz roka.

### Hrvatski

- U postojećem simulatoru učenik bira godinu i rok. Za tekući format najprije dobiva test s vezanim ulomkom, zatim sažetak pa odvojeni esej. Za pisanje ponuditi koncept, predaju čistopisa i broj riječi. U rezultatu odvojiti prvi dio (test + sažetak) od eseja i posebno iskazati ocijenjenost pisanih radova.
- Skriptu vezati uz poglavlja Čitanje književnog ulomka, Čitanje raspravnog teksta, Povijest i teorija književnosti, Gramatička analiza, Pravopis u kontekstu, Sažetak bez vlastitog komentara i Interpretacijski esej. Za esej 2027. pripremiti šest autorskih vodiča za Camusova *Stranca*, *Zločin i kaznu*, *Novelu od Stanca*, propisani Matošev izbor novela, *Hamleta* i Šimićev izbor pjesama. Svaki vodič treba pokazati prelazak od konkretnog ulomka do cjeline djela. Razlikovati godišnji izbor od šireg popisa za čitanje.
- Primjer: izdvajanje glavne misli → „Tvrdnja i ključni argument“ → iz autorskog raspravnog odlomka sastaviti sažetak pa vrednovati sadržaj, organizaciju i jezičnu točnost. Pribaviti rubrike za točan rok, prava na ulomke i odobrenu mapu postojećih `h01…` na ishode. [Katalog, osobito godišnji popis na tiskanoj str. 20](https://www.ncvvo.hr/wp-content/uploads/2026/09/HRV-2027.pdf#page=22)

### Engleski

- Zadržati odabir A/B i postojeće čitanje, audio, pisanje, predaju i nastavak rada. Na B pisanje dijeli mjerač vremena s čitanjem. A traži esej od 200–250 riječi, B poruku od 80–100. Uskladiti katalog skripti, vidljivu razinu, čitač i zadatke. Usporedbu sa službenim prosjekom prikazati samo kada odgovaraju godina, rok, razina i izvor.
- Poglavlja B: pronalaženje detalja u obavijesti, kronologija dijaloga, svakodnevni rječnik, poruka s odgovorom na sve odrednice. Poglavlja A: tvrdnja i implicitni stav, parafraza i kolokacije, slušanje rasprave, struktura argumentacijskog eseja, povezivanje odlomaka i samoprocjena prema rubrici. Primjer: zaključiti stav govornika → „Suglasnost uz ogradu“ → odabrati parafrazu nakon slušanja i nakon predaje označiti zvučni dokaz.
- Za svaki postojeći rok upariti originalnu knjižicu, ključ, stazu, izvorne cjeline i ljestvicu. Posebno evidentirati nedostajuće cjeline i zimske, ljetne, jesenske te prvi/drugi rok po izvornom nazivu. [Katalog i primjeri razina](https://www.ncvvo.hr/wp-content/uploads/2026/09/ENG-2027.pdf)

### Njemački

- Preuzeti engleski tijek s MP3-om i editorom. Za B dati zajedničkih 100 minuta čitanju i pisanju, za A zaseban esej. Prema katalogu A odgovara B2, B razini A2+. Pisanje je 200–250 riječi na A i 80–100 na B. Potvrditi njemačku rubricu i pravila duljine. Urednik provjerava umlaut, ß i dopuštene odgovore u svakoj dopuni.
- B poglavlja: obavijesti i termini, red riječi i odvojivi glagoli, slušanje najave, funkcionalna e-poruka. A poglavlja: stav i namjera u komentaru, poveznici i odnosi u složenoj rečenici, parafraza u razgovoru, planiranje eseja i argumenti. Primjer: prepoznati promijenjeni dogovor → „Vremenske oznake u slušanju“ → u autorskom dijalogu izabrati novi termin i objasniti ulogu izraza *erst ab*. [Katalog njemačkog](https://www.ncvvo.hr/wp-content/uploads/2026/09/NJEM-2027.pdf)

### Francuski

- Za A (B1) i B (A2) upotrijebiti prikaz teksta i vezanih zadataka, povezivanje, izbor/dopunu, player i editor. Francuski model ima 35 bodova čitanja na A te 15 bodova pisanja na B. Za A pisani uradak ima 150–180 riječi, za B 60–80. Provjeriti predložak, broj slušanja i francusku ljestvicu svakog roka.
- B poglavlja: najave i oglasi, ključne informacije u dijalogu, članovi i zamjenice u kontekstu, kratka poruka. A poglavlja: slijed događaja i vremena, stav autora i poveznici, razgovorni registar, obrazložen odgovor s odlomcima. Primjer: izdvojiti razlog promjene → „Uzrok i posljedica u obavijesti“ → povezati tri para poruka i razloga. Omogućiti apostrof, dijakritike i francusko brojanje riječi prema rubrici. [Katalog francuskog](https://www.ncvvo.hr/wp-content/uploads/2026/09/FRA-2027.pdf)

### Talijanski kao strani jezik

- Ponuditi A (B1) i B (A2), s čitanjem, slušanjem i pisanjem. Zasebna je iskaznica „Talijanski jezik – strani“, s A uratkom od 150–180 ili B porukom od 60–80 riječi. Preuzeti ENG navigaciju blokova i spremanje nacrta. Pribaviti rubriku, nazive zvučnih staza i talijanske upute za oba izdanja.
- B poglavlja: kratki oglas i vozni red, članovi i slaganje, razgovor o dogovoru, odgovor na poziv. A poglavlja: tekst s prazninama, kontrast prošlih vremena, slušanje namjere i stupnja sigurnosti, strukturirani pisani odgovor. Primjer: iz konteksta razlikovati opis od događaja → „Imperfetto i passato prossimo“ → dopuniti autorsko pripovijedanje i nakon predaje obrazložiti izbor. [Katalog talijanskog kao stranog](https://www.ncvvo.hr/wp-content/uploads/2026/09/TAL-2027.pdf)

### Španjolski

- Preuzeti ENG player, grupiranje teksta i pitanja, predaju pisanog odgovora i rezultate po vještini. B (A2) povezuje čitanje i pisanje te traži 60–80 riječi. Na A (B1) odvojiti pisanje od 150–180 riječi. Za strojnu provjeru svake kratke čestice španjolski autor utvrđuje prihvatljivost znakova poput ñ i naglasaka.
- B poglavlja: raspored i poruke, svakodnevni leksik, glavni podatak iz razgovora, kratak odgovor prijatelju. A poglavlja: pripovijedanje u prošlosti, razlikovanje činjenice i mišljenja, veznici i slijed argumenata, uređivanje pisanog uratka. Primjer: prepoznati stav govornika → „Sumnja i sigurnost u dijalogu“ → upariti govornika s parafrazom i označiti dokaz nakon predaje. Pribaviti izvorni audio, upute i jezično pregledane distraktore. [Katalog španjolskog](https://www.ncvvo.hr/wp-content/uploads/2026/09/SPA-2027.pdf)

### Latinski

- Preuzeti hrvatski prikaz ulomka s pripadnim pitanjima i engleski model verzionirane razine. A otvara zasebne panele za prozu i stih, B jedan polazni tekst. U kratkom odgovoru dopustiti varijante samo ako ih potkrepljuje ključ. Potrebni su odgovarajuće izdanje izvornika, prava na prijevod i predmetni pregled gramatičkih rješenja.
- B poglavlja: deklinacije i služba padeža, glagolski oblici, sintaksa jednostavne rečenice, romanizmi i rimski život. A dodaje konstrukcije i zavisne rečenice, čitanje proze Cezara i Cicerona te stiha Ovidija i Vergilija, retoriku i povijesni kontekst. Primjer: razriješiti odnos participa i imenice → „Slaganje i sintaktička uloga“ → povezati oblik iz autorske rečenice s imenicom i upisati padež. [Katalog latinskog](https://www.ncvvo.hr/wp-content/uploads/2026/09/LAT-2027.pdf)

### Grčki

- Jedinstveni ispit treba hrvatski prikaz ulomka, izbor, kratki odgovor i dopunu. Očuvati politoničke znakove, podržati unos tipkovnicom i pomoćnu paletu znakova, a izbor prihvatljivih pravopisnih varijanti prepustiti ključu. U rezultatu prikazati sve tri domene.
- Poglavlja: alfabet i naglasci, imenske i glagolske paradigme, sintaktičke veze, čitanje polaznog teksta i dopuna prijevoda, književni žanrovi, civilizacija i antička baština. Primjer: protumačiti značenje u izvornom tekstu → „Riječ u sintaktičkom kontekstu“ → dopuniti hrvatski prijevod prema označenoj grčkoj sintagmi. Pribaviti izdanje svakog polaznog teksta, potvrdu prikaza znakova i dopuštene prijevodne inačice. [Katalog grčkog](https://www.ncvvo.hr/wp-content/uploads/2026/09/GRK-2027.pdf)

### Češki

- Preuzeti hrvatski ekran polaznog teksta i nacrt pisanog rada. Ponuditi četiri tipa polaznih tekstova (lirski, epski, dramski, neknjiževni), zatim samostalna pitanja. Pisanje ima svoju češku rubriku. Pribaviti izvorna djela i urednika češkog jezika, uključujući provjeru č, ř i ě.
- Poglavlja: čitanje pjesme i proze, dramski govor, izvlačenje tvrdnje iz neknjiževnog teksta, književna povijest i teorija, sintaksa i pravopis, logična građa pisanog rada. Primjer: prepoznati kako izbor riječi određuje ton → „Pripovjedni glas“ → izabrati tumačenje i potkrijepiti ga dijelom ulomka u vježbi. [Katalog češkog](https://www.ncvvo.hr/wp-content/uploads/2026/09/CES-2027.pdf)

### Srpski

- Hrvatski raspored teksta i pisanja primijeniti na književnost i jezik, a zatim na interpretativni ili komparativni esej. Sačuvati izvorno pismo knjižice i omogućiti uredan unos ćirilice. Za kratke odgovore i alternativno pismo pribaviti službenu osnovu prije uključenja normalizacije.
- Poglavlja: razumijevanje proze i poezije, književnopovijesni kontekst, stil i jezik, pravopis, kratko obrazloženje, usporedna teza i dva tekstualna dokaza. Primjer: usporediti pripovjedne perspektive → „Teza s dvama dokazima“ → povezati zaključak s po jednim mjestom u svakom autorskom tekstu. Pribaviti rubrici pripadno izdanje, popis djela i pregled izvornog pisma. [Katalog srpskog](https://www.ncvvo.hr/wp-content/uploads/2026/09/SRP-2027.pdf)

### Mađarski jezik i književnost

- Preuzeti čitanje ulomka, grupirane zadatke i hrvatski editor eseja. Odvojeno spremiti test i interpretaciju djela. Za 2027. prvi dio traje 90 min. Pribaviti tip svake čestice iz knjižice, rješenja na mađarskom i tablicu uvjeta za vrednovanje duljine eseja.
- Poglavlja: razumijevanje obavijesnog i književnog teksta, književna razdoblja i stil, uloga nastavaka i tvorba riječi, analiza stihova, interpretacijska teza i organizacija eseja. Primjer: potkrijepiti interpretaciju → „Motiv i njegova promjena“ → povezati dvije slike u ulomku pa napisati argumentirani odlomak. Urednik provjerava unos ő/ű i automatsko brojanje riječi. [Katalog mađarskog](https://www.ncvvo.hr/wp-content/uploads/2026/09/MAG-2027.pdf)

### Talijanski jezik i književnost

- Preuzeti hrvatski raspored književnog teksta i eseja. Model višedijelnog zadatka treba prikazati jedan skup dopuna i zasebno bodovati njegove čestice. U pisanju prikazati odabir analize književnog/neknjiževnog teksta, argumentacijskog ili pripovjednog rada i pohraniti taj odabir uz tekst.
- Poglavlja: tekstualna analiza proze i poezije, razdoblja i autori talijanske književnosti, publicistički tekst, morfologija i registar, argumentacija s izvorom i pripovjedna struktura. Primjer: uočiti vezu registra i učinka → „Glas pripovjedača“ → izabrati obilježje u tekstu, zatim autorski odlomak preoblikovati u drugom registru. Pribaviti četverodijelni tekstualni korpus, prava i izvorne kriterije za odabrani pisani oblik. [Katalog talijanskog jezika i književnosti](https://www.ncvvo.hr/wp-content/uploads/2026/09/ITA-2027.pdf)

## Podaci koje prvo treba prikupiti

| Zbirka | Što je utvrđeno | Što još uvjetuje odluku |
|---|---|---|
| Godišnji format | Dvanaest PDF-ova i službeni vremenik. | Za svaku varijantu drugi predmetni čitatelj treba povezati svaki ishod, tablicu, vrstu zadatka i dimenziju rubrike s točnom stranicom. Za latinski izborni dio posebno dokumentirati prijavnu razinu. |
| Arhivski rokovi | U svih 18 navedenih ZIP-ova prvoga roka 2025./2026. utvrđena je prisutnost knjižice i ključa. Deset paketa modernih stranih jezika sadrži MP3. Za drugi rok postoji zasebna objava s različitim izborom dostupnih datoteka. | Za svaki predmet i razinu popisati najnovije stvarno objavljene rokove, izdanje, službenu šifru, knjižicu, list, ključ, zadatak pisanja, rubriku, audio, prava i kasniju ispravku. Ako nema priloga, označiti točno koji nedostaje. |
| Nastavni materijal | Postoje hrvatska i engleska struktura preglednika i lokalni izvori poglavlja. | Otvoriti svako oglašeno poglavlje po razini, popisati objašnjenja, riješene primjere i samostalne zadatke, a zatim izraditi matricu „ishod × poglavlje × stvarni zadatak“. Za svako djelo evidentirati izdanje, prevoditelja i prava. |
| Snimke i distribucija | NCVVO uz provedene ispite ograničava uporabu materijala na besplatnu pripremu učenika. Postojeći engleski host je tehničko odredište. | Za isječak, preradu, ponovno hostanje i svako korištenje uz naplatni paket evidentirati dopušteni opseg ili pribaviti odgovarajuću suglasnost. Do razrješenja koristiti službenu poveznicu ili posebno ugovorenu autorsku snimku za oglednu vježbu. Izvorni ispit sa slušanjem bez dopuštene dostupne snimke prikazati kao djelomičan. |

Za katalog pitati „Kakav je format ove godine?“, a za stvarni rok „Koji su zadaci, ključevi i snimke bili baš u toj knjižici?“. Nesklad se evidentira uz oba izvora. Primjer koji mijenja proizvodnu odluku jest maksimum za češki i srpski. Katalozi za 2027. daju 80 i 85, a odluka o ocjenama za 2025./2026. ima vlastite ljestvice. Stari rezultat zadržava tadašnje mjerilo. [Arhiva provedenih ispita](https://www.ncvvo.hr/kategorija/drzavna-matura/provedeni-ispiti/) · [Odluka za 2025./2026.](https://www.ncvvo.hr/wp-content/uploads/2026/06/Odluka-o-mjerilima-za-utvrdivanje-ocjena-na-ispitima-drzavne-mature-2025.__2026.pdf)

## Radni prijedlog zajedničkog sučelja

1. **Odabir.** Predmet → razina ako postoji → godina i rok → pregled stvarno raspoloživih cjelina, vremena, materijala, dostupnosti zvuka i načina rada. Za javne stranice slijediti naslovnicu, za radni dio postojeći matematički simulator. Prema D6 preskočiv je uvod samo na prvom posjetu naslovnici ili na zahtjev. Pri otvaranju ispita ili lekcije prikazati lokalno učitavanje, grešku i ponovni pokušaj.
2. **Rješavanje.** Desktop prikazuje izvorni tekst uz zadatak, dostupnu navigaciju i alatnu traku s vremenom. Mobitel ima jednu kolonu, otvaranje teksta ili povratak na isti zadatak bez gubitka unosa, pregled označenih pitanja i dosegljivu predaju. Odlomci, numeriranje stihova, praznine i poveznice sa zadacima ostaju čitljivi pri povećanju. Cijeli zadatak može se riješiti tipkovnicom. Za povezivanje ponuditi i odabir iz popisa. Hrvatska oznaka sučelja i jezik zadatka imaju zasebne jezične oznake čitača zaslona.
3. **Zvuk i pisanje.** Učenik prije pokretanja testira zvuk neovisnim uzorkom. Pravila ponavljanja i trajanja u simulaciji dolaze iz izvornog roka. U vježbi dopušteno je ponavljanje prema dostupnim pravima. Mrežni prekid, oznake staze i stanje spremanja moraju biti vidljivi i čitaču zaslona. Transkript i obrazloženi odgovor prikazati u odobrenom načinu povratne informacije. Prilagođeno izdanje ili vrijeme imaju vlastitu oznaku i službeni temelj kada se predstavljaju kao službena prilagodba. Odvojiti koncept od predanog teksta, čuvati dijakritike, pravopis i pismo.
4. **Načini i paketi.** Prema D5 Free dobiva stvarni ispit i prva tri lista zadataka u vježbi, Standard punu vježbu i statičku razradu, Pro profesora, dnevni izazov i adaptivno učenje prema dostupnosti. Službeni materijal ograničen na besplatnu uporabu i autorske naplatne značajke imaju odvojeno evidentirana prava. U ispitu nema otkrivanja ključa ni AI pomoći za rješenje. Za vježbu obrazloženje vodi u postojeću lekciju i omogućuje povratak na isti zadatak. Naplativi AI pozivi traže zasebnu odluku.
5. **Predaja i rezultat.** Prije završetka prikazati broj praznih, označenih i spremnih odgovora. Nakon potvrde server vraća ostvarene bodove i osnovicu po cjelini, pondere, čekanje na ručno bodovanje i izvor mjerila. Esej bez ocjene ostaje „čeka vrednovanje“. Ako službeni prag još nije objavljen, pokazati bodove i postotak ocijenjenog dijela. Službenu ocjenu ili status prolaza izračunati tek uz potpune sastavnice i mjerilo pripadnog roka. Rubrika s vlastitom procjenom učenika nosi tu oznaku. Omogućiti nastavak nakon prekida te povratak iz lekcije na vlastiti predani pokušaj.

## Predloženi podatkovni ugovor i urednički postupak

| Zapis | Minimalni sadržaj i odgovornost |
|---|---|
| Predmet i godišnja inačica | `subjectId`, službeni naziv i šifra, vrsta ispita, `level` (viša, osnovna ili jedna), jezik knjižice, školska godina, revizija kataloga, izvor i status. Zasebno voditi dostupnost ispita, vježbe, skripte, zvuka i objašnjenja. Registar predmeta u aplikaciji usklađuje se s `ispiti` i `skripte`. |
| Stvarni ispit | Trajni `examId` i izvorni ključ, rok, službena šifra kompleta, verzija, izvori knjižica i ključa s kontrolnim zbrojevima. Cjeline imaju zadani redoslijed, minute, zajednički ili zasebni sat, očekivane čestice, maksimum i ponder. `sadrzaj` vodi izvore i uparivanje. Nepoznata vrijednost ostaje nepoznata. |
| Zadatak i medij | Stabilan `itemId`, broj zadatka i podčestice, veza s polaznim tekstom, cjelina i ishod, tip unosa, izvorna stranica, jezik, zvučni zapis, vremenski raspon ili cijela staza, oznaka prava. Privatni dio čuva ključ, dopuštene varijante, ponder i rubriku. Učeniku bez potrebe za ključem stižu samo dopušteni podaci njegova pokušaja. |
| Skripta i razrada | `lessonId`, razina, ishodi, autor/urednik, verzija, upotrijebljeni izvori i prava, objašnjenje, riješen primjer, samostalni zadatak i potvrđeno odredište čitača. Urednički prihvaćena razrada navodi zašto je odgovor točan i objašnjava tipičnu pogrešku. Nedostajuća lekcija zadržava prazno odredište. |
| Pokušaj | `attemptId`, stvarna verzija ispita i ljestvice, korisnik, način, odgovori po česticama, stanje pojedinih blokova, ručno bodovanje po kriteriju i status spremanja. `ispiti` i `server` moraju pri istoj ponovno poslanoj predaji vratiti isti rezultat. Osvježenje stranice ili kasnija korekcija ključa ne prepisuju završeni pokušaj. |

Autor prvo usporedi knjižicu i ključ istoga roka, utvrdi pristup izvorniku i mapira čestice na katalog odgovarajuće godine. Za novi tekst ili snimku prilaže vlastiti izvornik i dopuštenje uporabe. Autor skripte za svaki ishod napiše objašnjenje, pokaže cijeli postupak na vlastitom primjeru te zada drugu vježbu s obrazloženim rješenjem. Drugi predmetni čitatelj provjerava jezik, bodovanje, pripadnost godini i alternativne odgovore. Daniel ili imenovani urednik prihvaća verzionirane lokalne izvore. Naknadna ispravka dobiva novu verziju i opis utjecaja na već predane radove.

## Redoslijed za odluku nakon prikupljanja

| Korak | Predloženi rezultat i kriterij završetka |
|---|---|
| 1. Evidencija | Za 12 predmeta i 18 varijanti otvoriti matricu izvor–godina–rok–razina–prava. Svaka tvrdnja o formatu ima stranicu. Svaka arhivska jedinica ima dokaz o datoteci ili označenu prazninu. Predmetni tim razrješava sporne prijavne kombinacije i mjerila. |
| 2. Postojeća jezgra | Za hrvatski i engleski usporediti barem jedan potpuni noviji i jedan različiti stariji format s izvornim rokom. Na B engleskog provjeriti zajednički sat, na hrvatskom dva uvjeta prolaza, na objema razinama stvarno otvaranje poglavlja. Prihvat pokriva desktop, mobitel, tipkovnicu, nastavak rada i nedostupan audio. |
| 3. Odluka o prvom proširenju | Ako izvori, prava i predmetni autori to dopuštaju, njemački je prikladan prvi moderni pilot jer iskušava novi jezik s duljim osnovnim blokom. Grčki ili latinski iskušava klasični tekst i kratke odgovore, a manjinski pilot vlastito pismo ili novu rubriku. Odabir i redoslijed ovise o matrici. |
| 4. Prihvat pojedinog predmeta i razine | Predmetni stručnjak i urednik potvrđuju podudaranje svih objavljenih čestica i ključeva, puni zbroj i pondere, slučaj neocijenjenog rada, cjelovitost dopuštenih medija i funkcionalnost svake oglašene lekcije. Svaki dostupni rok mora proći vlastiti prihvat. Samostalan pregled bez pokrivenosti svih cjelina može se objaviti kao djelomična vježba. |
| 5. Odluka vlasnika | Tek nakon prihvata vlasnik može odobriti promjenu opsega i status za određenu sposobnost, razinu i rok. Najavljena stavka nema ulaz u stvarni ispit. Svaka nova školska godina dobiva vlastitu provjeru kataloga, rasporeda, pragova i prava. |
