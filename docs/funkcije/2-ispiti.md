# Plan funkcija: ispiti

Područje: modul `ispiti`, 13 funkcija. Stanje je provjereno čitanjem koda 26. 12. 2026. Aplikacija nije pokretana.

**Zajednička mehanika, vlastit tijek.** Za svih 28 predmeta zajedničko je: početak, sat, čuvanje odgovora, predaja, zapis rezultata, vježbanje i prijava pogreške. Svaki predmet sam zadaje dijelove ispita, trajanje, vrste zadataka, pribor, način ocjenjivanja i prikaz zadatka. Predmet se dodaje podacima, ne posebnim kodom. U popisu predmeta danas su 24; nedostaju Srpski, Mađarski, Češki i Talijanski kao materinski.

**Oznake.** S je do nekoliko dana, M jedan do dva tjedna, L više od toga. „Otvoreni odgovor” je zadatak koji ocjenjuje čovjek.

### 1. Početni ekran ispita

- **Danas:** Prikazuje popis predmeta po skupinama s oznakama dostupno, u provjeri i uskoro. Ne prikazuje započeti ispit, zadnji rezultat ni predmete koje je učenik odabrao.
- **Cilj za učenika:** U deset sekundi znam što mi se danas najviše isplati riješiti.
- **Kako treba raditi:**
  1. Ako postoji započeti ispit, on je prvi, s preostalim vremenom i dijelom na kojem je učenik stao.
  2. Ispod je izbor vremena: „Imam 10 minuta”, „Imam 40 minuta”, „Imam cijeli ispit”.
  3. Za odabrano vrijeme ekran nudi jedan prijedlog s razlogom, na primjer: „Šest zadataka koje si promašio u roku 2024. ljeto”.
  4. Slijede odabrani predmeti: datum mature, zadnji službeni rezultat i broj riješenih rokova. Ostali predmeti su iza „Svi predmeti”.
  5. Prazno stanje: učenik bira predmete ili odmah otvara ispit gosta. Nema praznih grafova.
  6. Bez veze ostaje zadnje poznato stanje s vremenom osvježavanja. Na drugom uređaju vidi se isto jer se čita s računa.
- **Bolje ideje:**
  - **Prijedlog prema vremenu koje imam (preporuka).** Učenik često odustane jer cijeli ispit traje tri sata. Zadatak za deset minuta uklanja taj izgovor i vraća ga sutra.
  - **„Lagani povratak”.** Nakon sedam ili više dana stanke prvi je prijedlog kratak skup iz tema koje su mu išle dobro. Lagan početak je bolji od popisa svega što je propustio.
  - **Prioritet po datumu i pokrivenosti.** Uz predmet piše jedna činjenica, npr. „Matura za 34 dana, riješen 1 od 3 dijela”. Učenik vidi koji predmet zanemaruje, a ne samo onaj koji voli.
- **Po planu:** Gost vidi predmete i ispit gosta. Besplatan račun: nastavak ispita, službeni rezultati i prijedlog cijelog ispita. Standard: prijedlozi po temama i pogreškama. Pro: isto, uz AI razgovor o izboru iz mjesečnih 150 poruka.
- **Treba prije toga:** Zajednički popis odabranih predmeta (dashboard#5, #6, plan-ucenja#9, checklist#6), nastavak s računa (funkcija 4), dopuna popisa predmeta na 28.
- **Gotovo je kad:** (1) započeti ispit otvara se jednim dodirom i na drugom uređaju; (2) svaki prijedlog ima razlog izveden iz učenikovih zapisa; (3) novi račun na ekranu nema nijedan prazan pokazatelj; (4) tekst o dostupnim predmetima dolazi iz popisa, a ne iz ručno upisane rečenice.
- **Veličina i prioritet:** M; nastavak i odabrani predmeti prije lansiranja, prijedlog prema vremenu uz lansiranje.

### 2. Stranica predmeta s rokovima

- **Danas:** Engleski pokazuje riješene ispite i nastavak, hrvatski preporučuje ispit po najslabijoj temi, ali ne označava riješene, a novi predmeti imaju samo običan popis. Isti podatak zato izgleda i radi različito po predmetima.
- **Cilj za učenika:** Znam koji rok riješiti sljedeći i koji sačuvati za kraj.
- **Kako treba raditi:**
  1. Na vrhu piše kako ispit izgleda: dijelovi, trajanje, bodovi i pribor za razinu koju učenik polaže.
  2. Rokovi su po godinama. Svaki ima stanje: neriješen, započet, predan (službeni bodovi), ponovljen, u provjeri.
  3. Uz svaki rok piše što se boduje samo, a što ostaje za samoprocjenu.
  4. Prije prvog početka jasno piše da je prva predaja službena i da se ne može ponoviti kao službena. Učenik potvrdi ili odgodi početak.
  5. Predmet bez provjerenog roka kaže što nedostaje i nudi skriptu. Ne prikazuje lažni datum dolaska.
  6. Bez veze popis ostaje vidljiv, a početak ispita čeka vezu. Stanja na drugom uređaju dolaze s računa.
- **Bolje ideje:**
  - **Sačuvaj rok za generalnu probu (preporuka).** Aplikacija predloži da najnoviji neriješeni rok ostane netaknut do zadnja tri tjedna i skriva njegove zadatke iz svih vježbi. Zadatak koji je učenik već vidio više ne mjeri njegovo znanje.
  - **Oznaka „koliko nalikuje tvojoj maturi”.** Stariji rok s drukčijim trajanjem ili dijelovima ima kratku napomenu o razlici prema važećem katalogu. Učenik ne troši tri sata na oblik ispita koji više ne postoji.
  - **Rok po dijelovima.** Dio ispita može se otvoriti kao zasebna vježba, npr. samo slušanje. Učenik dobiva samo bodove za taj dio, a rješenja tek nakon predaje cijelog roka. Rok nosi oznaku „djelomično viđen” i ne ulazi u usporedbu.
- **Po planu:** Gost: opis ispita i jedan rok. Besplatan račun: svi rokovi i stanja. Standard: preporuka roka po temama i rok po dijelovima kao vježba. Pro: bez dodatnih pravila za rokove.
- **Treba prije toga:** Podaci o dijelovima i trajanju po roku (hrvatski u ispiti#18, zajednički dijelovi u ispiti#20), usporedba oblika s katalogom, oznaka sačuvanog roka u računu.
- **Gotovo je kad:** (1) svih 28 predmeta koristi ista stanja roka; (2) početak prvog pokušaja traži jednu jasnu potvrdu; (3) sačuvani rok ne pojavljuje se u vježbi ni u preporukama; (4) nijedan rok nema trajanje ili bodove bez izvora; neprovjereni podatak je označen.
- **Veličina i prioritet:** M; stanja i upozorenje prije lansiranja, sačuvani rok uz lansiranje.

### 3. Tijek ispita i vrijeme

- **Danas:** Engleski vodi ispit po dijelovima sa zasebnim satom, a novi predmeti imaju jedno ukupno trajanje. Hrvatski ima skrivanje sata, a matematika oznake, ocjenu sigurnosti i vrijeme po zadatku, ali nijedna od tih mogućnosti ne vrijedi za sve.
- **Cilj za učenika:** Naučim rasporediti vrijeme tako da na maturi ne ostavim lake bodove.
- **Kako treba raditi:**
  1. Uvodni ekran navodi dijelove, trajanje, pribor i pravilo povratka na prethodni dio.
  2. Sat vrijedi za dio, onako kako predmet propisuje. Upozorenja su na 10 i 5 minuta, a prikaz sata može se sakriti.
  3. Učenik može preskočiti zadatak, označiti ga i vratiti se pregledom svih zadataka.
  4. Uz odgovor može označiti „siguran”, „nisam siguran” ili „pogađam”. To ne mijenja bodove.
  5. Kad vrijeme istekne, dio se zaključuje s postojećim odgovorima i otvara se sljedeći. Zadnji dio predaje ispit.
  6. Kad nema veze, rad se nastavlja, a odgovori čekaju slanje. Nastavak na drugom uređaju opisuje funkcija 4.
  7. Ako snimka ili slika ne stigne, sat se ne pokreće dok sadržaj dijela nije spreman.
- **Bolje ideje:**
  - **Rješavanje u dva kruga (preporuka).** U pregledu zadataka učenik ima „prvi krug” i „drugi krug”: najprije ono što zna, zatim označeno. Nakon ispita vidi koliko je lakih bodova ostalo neriješeno jer je predugo stajao na teškom zadatku. To je vještina koja nosi bodove bez novog gradiva.
  - **Tempo prema bodovima, ne prema broju zadataka.** Učenik na zahtjev vidi, npr. „prošlo 50 % vremena, obrađeno 35 % bodova”. Zadatak od četiri boda smije trajati dulje od zadatka za jedan bod.
  - **Zadnjih pet minuta.** Upozorenje vodi na prazne zadatke koji se mogu brzo popuniti. Nudi se samo ako predmet ne oduzima bodove za pogrešan odgovor.
- **Po planu:** Jednak tijek za sve račune. Gost ima isti sat, ali samo jedan ispit po predmetu. Analiza dvaju krugova i sigurnosti nakon ispita je Standard.
- **Treba prije toga:** ispiti#20 (dijelovi ispita), provjerena trajanja za svaki predmet i rok, popis dopuštenog pribora iz službenih uputa.
- **Gotovo je kad:** (1) hrvatski, engleski i jedan novi predmet prolaze istu mehaniku s različitim dijelovima; (2) istek vremena uvijek predaje spremljene odgovore; (3) svaki zadatak dostupan je tipkovnicom i na zaslonu mobitela; (4) sat ne kreće prije učitanog sadržaja.
- **Veličina i prioritet:** L; dijelovi i istek prije lansiranja, dva kruga i tempo uz lansiranje.

### 4. Prekid i nastavak

- **Danas:** Odgovori se čuvaju samo u pregledniku na istom uređaju, različito dugo po predmetima, a novi predmeti osim biologije nemaju čuvanje. U matematici sat stoji dok je ispit zatvoren, a u ostalima teče.
- **Cilj za učenika:** Ne gubim odgovore i ne strahujem da će mi mobitel upropastiti službeni pokušaj.
- **Kako treba raditi:**
  1. Početak ispita bilježi se na računu zajedno s krajem svakog dijela.
  2. Odgovor se odmah sprema na uređaj, a na račun nekoliko sekundi poslije. Ekran kaže „spremljeno” ili „čeka vezu”.
  3. Povratak nudi nastavak, predaju ili odustajanje. Pravilo sata isto je za sve predmete: sat teče.
  4. Na drugom uređaju otvara se zadnje spremljeno stanje. Prvi uređaj prelazi u čitanje, uz poruku gdje se ispit nastavlja.
  5. Ako je vrijeme isteklo bez veze, predaju se odgovori upisani prije isteka i učenik vidi što je predano.
  6. Bez započetog ispita kartica nastavka se ne prikazuje.
- **Bolje ideje:**
  - **Predaja koja čeka vezu (preporuka).** Ako veza nestane pri predaji, ispit dobiva stanje „predaja čeka” i sama se šalje pri povratku veze. Učenik vidi vrijeme zadnjeg spremljenog odgovora. Uklanja se najgori strah: sve sam napisao, a ništa nije otišlo.
  - **Jedna pošteno zabilježena stanka.** Učenik jednom po ispitu može prijaviti prekid do 15 minuta. Rezultat i dalje vrijedi, ali nosi oznaku „uz stanku” i ne ulazi u usporedbu. Tako obiteljski poziv ne uništi tri sata rada.
  - **Pretvori u vježbu.** Kad je prekid predug, učenik može nastaviti bez sata. Takva predaja nosi oznaku „vježba bez sata” i ne ulazi u usporedbu, a rješenja ostaju skrivena do predaje. Tko odustane od sata, ne odustaje od učenja. Traži dopunu pravila o prvoj predaji.
- **Po planu:** Nastavak je besplatan za svaki račun. Gost nastavlja samo na istom uređaju, 24 sata.
- **Treba prije toga:** Nova tablica za započete ispite s rokom brisanja, zajednički zapis stanja za sve simulatore, dovršetak ispiti#18, #20 i #22.
- **Gotovo je kad:** (1) ispit započet na računalu nastavlja se na mobitelu s istim odgovorima i satom; (2) gašenje preglednika gubi najviše zadnjih nekoliko sekundi rada; (3) dvostruko slanje iste predaje stvara jedan rezultat; (4) pravilo sata provjereno je istim testom u svakom predmetu.
- **Veličina i prioritet:** L; čuvanje na uređaju i predaja koja čeka vezu prije lansiranja, drugi uređaj uz lansiranje, stanka kasnije.

### 5. Predaja i rezultat po dijelovima

- **Danas:** Engleski prikazuje rezultat po dijelovima i težinama. Hrvatski daje ocjenu samo iz testa, matematika ima vlastiti izračun, a pragovi ocjena upisani su u kod i nisu vezani uz rok.
- **Cilj za učenika:** Znam koliko imam, što još nije ocijenjeno i koji su mi bodovi najbliži.
- **Kako treba raditi:**
  1. Prije predaje vidi se broj praznih i označenih zadataka po dijelu.
  2. Prvo se prikazuju osvojeni i mogući bodovi po dijelu, uz udio tog dijela u ispitu.
  3. Dio koji čeka ocjenu odvojen je. Ne računa se kao nula ni kao osvojen.
  4. Ocjena se piše samo kad su pragovi tog roka potvrđeni i svi dijelovi ocijenjeni. Inače stoji raspon s oznakom „procjena”.
  5. Prva predaja nosi oznaku „službeni pokušaj”, a ostale „vježba”.
  6. Ako slanje ne uspije, ostaje predaja koja čeka. Stari rezultati otvaraju se na svakom uređaju.
  7. Kad se ključ ispravi, stoje stari i novi rezultat te razlog promjene.
- **Bolje ideje:**
  - **Pošten raspon umjesto lažne točnosti (preporuka).** Primjer: „Sigurno imaš 48 bodova. Uz esej možeš doći do 78.” Učenik ne dobiva peticu iz testa kad pola ispita nije ocijenjeno.
  - **Najbliži bodovi.** Rezultat izdvoji zadatke označene s „nisam siguran” i one s djelomičnim bodovima te pokaže koliko nedostaje do sljedeće ocjene. „Pet bodova do četvorke, sedam ih je u temama koje već znaš” potiče više od postotka.
  - **Prvi je red o učenju, a ne o ocjeni.** Uz loš rezultat stoji jedna činjenica o dobrom dijelu i jedan sljedeći korak. Izbacuju se obećanja poput „prolaz je zajamčen”, jer ih rezultat ne može potvrditi.
- **Po planu:** Gost: samo ocjena i bodovi, odnosno raspon kad ocjena nije moguća. Besplatan račun: bodovi po dijelu, točno ili netočno i službeni odgovori. Standard: rezultat po temama i najbliži bodovi. Pro: usporedba kroz vrijeme.
- **Treba prije toga:** ispiti#18 i #22 za ujednačeno bodovanje, pragovi po roku s izvorom, preračun nakon ispravka ključa (osnova je u ispiti#18), poruka o promjeni rezultata.
- **Gotovo je kad:** (1) zbroj dijelova jednak je ukupnom rezultatu u svakom predmetu; (2) neocijenjeni dio nikad nije uračunat kao nula u konačnu ocjenu; (3) svaka procjena ima vidljivu oznaku; (4) ispravak ključa mijenja rezultat i stvara jednu obavijest.
- **Veličina i prioritet:** L; prije lansiranja, najbliži bodovi uz lansiranje.

### 6. Pregled pogrešaka nakon ispita

- **Danas:** Najviše nudi matematika: netočni, označeni, „siguran, a krivo” i oznake pogrešaka. Hrvatski ima objašnjenja i filtre, engleski popis pogrešaka, a u dijelu sučelja još piše da službeni odgovori traže Standard.
- **Cilj za učenika:** Razumijem zašto sam izgubio bodove i iste ne gubim ponovno.
- **Kako treba raditi:**
  1. Pregled ne počinje popisom od 40 pogrešaka, nego s tri koje je najvrednije ispraviti danas.
  2. Učenik najprije vidi zadatak i svoj odgovor te može pokušati ponovno.
  3. Zatim otvara službeni odgovor. Uz Standard vidi i objašnjenje te zašto ostali odgovori nisu točni.
  4. Jednim dodirom bira razlog: nisam znao, krivo pročitao, pogriješio u računu ili pisanju, nisam stigao, pogađao.
  5. Zadatak se vraća u vježbu za 2, 7 i 21 dan. Tri točna ponavljanja zatvaraju pogrešku.
  6. Bez pogrešaka se prikazuju točni zadaci označeni s „pogađam”. Popis je vezan uz račun, a promjene bez veze šalju se poslije.
- **Bolje ideje:**
  - **Drugi pokušaj prije rješenja (preporuka).** Učenik ispravlja sam, a tek zatim vidi odgovor. Razlika između „znao sam, pobrkao sam” i „ne znam” postaje vidljiva i određuje što dalje.
  - **Lažna sigurnost ima prednost.** Zadatak označen sa „siguran”, a netočan, ide prvi. Takvu pogrešku učenik ne traži sam jer misli da gradivo zna.
  - **Trošak navike.** Nakon tri ispita piše, npr. „Zbog krivog čitanja izgubio si 9 bodova”. Navika čitanja popravlja se brže od cijele teme i vrijedi u svakom predmetu.
- **Po planu:** Gost: ništa osim ocjene i bodova. Besplatan račun: točno ili netočno, službeni odgovor i drugi pokušaj. Standard: objašnjenje, razlozi, prioriteti i ponavljanje. Pro: AI objašnjenje uz zadatak iz mjesečnih 150 poruka.
- **Treba prije toga:** Zajednički zapis ishoda po zadatku, razlog pogreške i datum ponavljanja, pregledana objašnjenja. Kartica „Danas ponovi” već nastaje u grani dashboarda `feat/danas-ponovi` i treba koristiti isti raspored ponavljanja.
- **Gotovo je kad:** (1) besplatan račun vidi službeni odgovor u svakom predmetu; (2) ispravljena pogreška nestaje sa svih uređaja i iz kartice „Danas ponovi”; (3) zadatak bez provjerenog objašnjenja to otvoreno kaže; (4) učenik može završiti pregled od tri zadatka u deset minuta.
- **Veličina i prioritet:** M; službeni odgovori prije lansiranja, prioriteti i ponavljanje uz lansiranje.

### 7. Vježbanje po temama

- **Danas:** Hrvatski, matematika i engleski imaju svaki svoje načine: dnevni izazov, prilagođeni skup, trening, zagrijavanje i ponavljanje. Vježba koristi samo zadatke iz predanih ispita, a neuspjelo spremanje rezultata ne ponavlja se.
- **Cilj za učenika:** U kratkom vremenu popravim temu koja mi nosi bodove i znam kad mogu dalje.
- **Kako treba raditi:**
  1. Četiri naziva spajaju se u jednu radnju „Vježbaj”, s izborom teme i duljine od 5, 10 ili 20 zadataka.
  2. Skup sadrži dospjele pogreške, slabu temu i nekoliko zadataka iz drugih tema.
  3. Učenik odgovori, zatim vidi ishod. Rješenje se prikazuje tek nakon odgovora i samo ako je taj ispit već predan.
  4. Svaki se odgovor sprema odmah, pa prekid ne briše skup. Drugi uređaj nastavlja od istog zadatka.
  5. Na kraju piše što se promijenilo i kad se tema vraća.
  6. Prazno stanje: tko nema predanih ispita, dobiva kratka autorska pitanja iz skripte (ispiti#25) ili prvi ispit. Zadaci iz nepredanih rokova ne otkrivaju se.
- **Bolje ideje:**
  - **Tema se zatvara dokazom (preporuka).** Tema je „sigurna” kad učenik točno riješi zadatke iz dva različita roka, na dva različita dana. Deset točnih zaredom iste večeri nije dokaz znanja, a stalno vježbanje poznatoga troši vrijeme.
  - **Miješani završetak.** Zadnja dva zadatka dolaze iz teme koju učenik lako zamijeni s ovom, bez naziva teme. Na maturi nitko ne napiše koju metodu treba upotrijebiti.
  - **Parnjak zadatku.** Nakon pogreške slijedi zadatak s istim zahtjevom iz drugog predanog roka. Učenik provjerava postupak, a ne pamćenje slova B.
- **Po planu:** Gost: nema vježbe izvan prvog poglavlja. Besplatan račun: prva 3 pitanja. Standard: sve. Pro: pitanje AI-ju uz zadatak; zadaci koje slaže AI ne ulaze u napredak dok nisu provjereni.
- **Treba prije toga:** Zadaci vezani uz temu i zahtjev kataloga, spremanje po odgovoru, dogovor o zajedničkom rasporedu ponavljanja sa skriptama i igrama. Popis mogućnosti po planovima treba uskladiti: dio vježbanja danas je vezan uz Pro, a odluka je Standard.
- **Gotovo je kad:** (1) svaki predmet ima isti ulaz u vježbu i vlastiti prikaz zadatka; (2) nijedno rješenje iz nepredanog ispita nije prikazano; (3) prekid nakon sedmog zadatka čuva svih sedam ishoda; (4) „sigurna” tema otvara se ponovno nakon dvije nove pogreške.
- **Veličina i prioritet:** L; jedinstveni ulaz i spremanje prije lansiranja, zatvaranje teme uz lansiranje.

### 8. Esej, sažetak i drugi otvoreni odgovori

- **Danas:** Hrvatski ima pisanje sa satom, brojačem riječi i smjernicama, ali tekst ostaje na uređaju, a samoprocjena se ne sprema. AI ljestvice od 20 i 10 bodova nisu službene, a pisanje iz engleskog se ne boduje.
- **Cilj za učenika:** Znam što u mojem tekstu nosi bodove i što prvo popraviti.
- **Kako treba raditi:**
  1. Učenik vidi zadatak, broj riječi, vrijeme i kriterije za taj rok. Može otvoriti polje za plan.
  2. Tekst se čuva na uređaju i na računu. Bez veze pisanje se nastavlja, a sat ostaje isti nakon osvježavanja.
  3. Nakon predaje učenik se sam ocjenjuje po službenim kriterijima, stavku po stavku.
  4. Uz Pro može zatražiti AI prijedlog, uz razlog i mjesto u tekstu. To je uvijek „prijedlog”, a ne ocjena.
  5. Može doraditi jedan odlomak i usporediti dvije verzije.
  6. Zadaci s postupkom, analizom slike ili glazbe te prijevodom koriste isti okvir, s kriterijima svojeg predmeta.
  7. Rad na papiru može se odmah samoprocijeniti. Prazan odgovor ne šalje se na procjenu.
- **Bolje ideje:**
  - **Najprije procijeni sam, zatim usporedi (preporuka).** AI prijedlog otvara se tek nakon samoprocjene, a ekran ističe najveću razliku. Učenik uči kriterije, a na maturi može provjeriti svoj tekst bez pomoći.
  - **Pokaži mi dokaz.** Za svaki kriterij učenik označi rečenicu koja ga ispunjava. Ako je ne nađe, zna što nedostaje. Radi bez AI-ja i vrijedi u esejima svih predmeta.
  - **Vježbaj dio, ne cijeli esej.** Skup od 15 minuta: samo teza, samo uvod ili samo jedan argument s primjerom. Većina učenika ne napiše dovoljno eseja jer svaki traje previše.
  - **Popravak jednog odlomka.** Druga procjena odnosi se samo na promijenjeni dio. Učenik vidi učinak, a trošak AI-ja je manji.
- **Po planu:** Gost: ništa. Besplatan račun: pisanje, službeni kriteriji i samoprocjena. Standard: ogledni odgovori i objašnjenja kriterija ondje gdje postoje. Pro: AI prijedlog, jedna procjena je jedna od 150 poruka.
- **Treba prije toga:** Službene ljestvice i pragovi po roku, pohrana teksta uz mogućnost brisanja, ispiti#18, ispiti#9 i ai-profesor#12. AI prijedlog troši postojeći mjesečni proračun, najviše 3 € po učeniku; ne traži novu uslugu.
- **Gotovo je kad:** (1) tekst i sat prežive osvježavanje i prelazak na drugi uređaj; (2) ljestvica odgovara izvoru roka ili jasno piše da nije službena; (3) AI prijedlog nikad ne ulazi u službeni rezultat ni usporedbu; (4) učenik može obrisati svoj tekst.
- **Veličina i prioritet:** L; čuvanje teksta i samoprocjena prije lansiranja, AI usporedba uz lansiranje, ostali predmeti redom kako dobivaju kriterije.

### 9. Usporedba s drugima

- **Danas:** Izračun postoji i traži najmanje deset prvih predaja, ali se rezultat učenicima praktično ne prikazuje. Tekst „od maturanata” bio bi netočan jer uspoređuje samo korisnike aplikacije.
- **Cilj za učenika:** Vidim je li zadatak bio težak svima ili samo meni.
- **Kako treba raditi:**
  1. Uspoređuju se samo prve službene predaje istog roka, razine i istih bodovanih dijelova.
  2. Ispod deset predaja piše „Još nema dovoljno rezultata”, bez broja koji bi zavarao.
  3. Učenik vidi u kojem je dijelu raspodjele i koliko je rezultata uključeno.
  4. Uz zadatak vidi koliko ga je učenika riješilo točno, ali tek nakon svoje predaje.
  5. Prikaz se može isključiti. Isključen ostaje i na drugom uređaju. Bez veze piše vrijeme zadnjeg izračuna.
- **Bolje ideje:**
  - **„Težak svima” i „promaknuo samo tebi” (preporuka).** Pogreške se dijele prema uspješnosti ostalih. Ono što većina zna nosi najdostupnije bodove i ide prvo u vježbu. Usporedba tada pomaže odluci, a ne samo ponosu ili strahu.
  - **Usporedba tek nakon pregleda.** Položaj se otvara kad učenik pogleda prve tri pogreške. Slab rezultat ne postaje prva i jedina poruka.
  - **Službeni prosjek odvojeno.** Ako za rok postoji objavljeni nacionalni prosjek, stoji uz izvor i nije pomiješan s korisnicima aplikacije. Učenik dobiva stvarni orijentir i dok je korisnika malo.
- **Po planu:** Gost: ništa i njegov ispit nikad ne ulazi u račun. Besplatan račun: položaj za službeni pokušaj. Standard: podjela pogrešaka po težini. Pro: promjena položaja kroz vrijeme. Odluka „usporedba do 2 i do 4” odnosi se na studije, ne na učenike.
- **Treba prije toga:** Provjereni službeni pokušaji u svim predmetima (ispiti#18, #22), usporedivi dijelovi ispita, izvor nacionalnih prosjeka.
- **Gotovo je kad:** (1) ispod deset rezultata nema ni postotka ni naznake položaja; (2) ponovljeni pokušaj i pokušaj gosta ne mijenjaju usporedbu; (3) tekst kaže „učenici u aplikaciji” i navodi broj; (4) ispravak ključa ponovno računa cijelu usporedbu tog roka.
- **Veličina i prioritet:** M; uz lansiranje, podjela pogrešaka kasnije kad bude dovoljno rezultata.

### 10. Statistika i spremnost po predmetu

- **Danas:** Matematika, engleski i hrvatski računaju spremnost ili predviđenu ocjenu svaki na svoj način, a novi predmeti nemaju ništa. Matematika pokazuje i postotak izgleda za ocjenu iz malog broja vlastitih rezultata.
- **Cilj za učenika:** Znam jesam li na putu prema cilju i što će me najviše pomaknuti.
- **Kako treba raditi:**
  1. Predmet ima tri odvojene činjenice: što je pokriveno, kako ide na službenim ispitima i koliko je znanje svježe.
  2. Vježba utječe na pokrivenost i svježinu, ali ne podiže rezultat ispita.
  3. Procjena raspona bodova pojavljuje se nakon dva službena ispita usporedivog oblika.
  4. Svaki broj otvara zadatke iz kojih je nastao.
  5. Prazno stanje: „Riješi prvi ispit” uz jednu radnju, bez nule koja izgleda kao ocjena.
  6. Računa se na jednom mjestu, pa svaki uređaj vidi isto. Bez veze ostaje zadnje stanje s datumom.
- **Bolje ideje:**
  - **Karta sigurnog, klimavog i neprovjerenog (preporuka).** Umjesto „spremnost 68 %”, teme su podijeljene u tri skupine s ukupnim bodovima iz službenih ispita. „Neprovjereno” je često veći rizik od slabe teme, a jedan postotak to skriva.
  - **Što bi najviše promijenilo procjenu.** Uz raspon stoji jedna radnja, npr. „Najveća nepoznanica je esej, vrijedi do 30 bodova”. Broj time vodi na sljedeći korak.
  - **Cilj dolazi iz studija.** Učenik koji je odabrao studij vidi koliko mu bodova iz ovog predmeta treba, a ne opću preporuku da skuplja petice. Vrijeme može uložiti u predmet koji mu donosi više.
- **Po planu:** Gost: ništa. Besplatan račun: riješeni ispiti i ocjene. Standard: karta tema, procjena raspona i najvažnija radnja. Pro: promjena kroz vrijeme.
- **Treba prije toga:** Jedan izračun umjesto triju, teme vezane uz katalog, zapis izvora (ispit, skripta, igra), pravilo za najmanji broj zadataka. Pokazatelj na nadzornoj ploči treba čitati isti izračun.
- **Gotovo je kad:** (1) isti učenik vidi isti broj u ispitima i na nadzornoj ploči; (2) tema s manje od pet zadataka nema postotak; (3) igra i vježba ne podižu procjenu ispita; (4) sučelje ne tvrdi da je ocjena sigurna ni da je prolaz zajamčen.
- **Veličina i prioritet:** M; micanje nepouzdanih postotaka prije lansiranja, karta tema uz lansiranje, vrijeme kasnije.

### 11. Ispit gosta

- **Danas:** Hrvatski, Matematika, Engleski i Sociologija nude najnoviji provjereni ljetni rok bez prijave. Nema sata ni pregleda svih zadataka, osvježavanje briše odgovore, a treba odgovoriti barem na polovicu.
- **Cilj za učenika:** Bez računa saznam gdje sam danas i isplati li mi se nastaviti.
- **Kako treba raditi:**
  1. Gost bira predmet i odmah vidi trajanje te što se boduje.
  2. Rješava jedan ispit s istim satom i pregledom zadataka kao ostali.
  3. Odgovori se čuvaju na uređaju 24 sata, pa osvježavanje ne briše rad.
  4. Rezultat su ocjena i bodovi. Ako dio nije ocijenjen, prikazuje se raspon i ne izmišlja ocjena.
  5. Uz besplatan račun može otvoriti službene odgovore za isti ispit. Rezultat se prenosi kao vježba i nikad nije službeni.
  6. Bez veze predaja čeka. Nastavak na drugom uređaju traži račun. Predmet bez provjerenog ispita nudi prvo poglavlje.
- **Bolje ideje:**
  - **Rezultat koji ne nestaje (preporuka).** Gost rješava prvo, a tek zatim odlučuje o računu, i ništa ne mora ponoviti. Prijava nakon tri sata rada bez gubitka jača je pozivnica od obećanja na naslovnici.
  - **Stani nakon prvog dijela.** Gost može završiti jedan dio i dobiti bodove za njega, bez ocjene cijelog ispita. Ne ovisi o tome ima li tri slobodna sata.
  - **Rok gosta nije najnoviji.** Za gosta se odabire provjereni rok koji nije preporučen za generalnu probu. Današnje pravilo potroši upravo ispit koji je kasnije najvredniji.
- **Po planu:** Gost: jedan ispit po predmetu, ocjena i bodovi. Besplatan račun: službeni odgovori za taj ispit i svi ostali ispiti. Standard i Pro ne mijenjaju ispit gosta.
- **Treba prije toga:** Provjeren ispit za svaki predmet, prijenos u račun, isto pravilo prijenosa kao za prvo poglavlje skripte.
- **Gotovo je kad:** (1) osvježavanje ne briše nijedan odgovor; (2) gost ne dobiva popis točnih i netočnih zadataka ni rješenja; (3) rezultat nakon registracije ima oznaku „vježba” i ne ulazi u usporedbu; (4) prikazuju se samo predmeti s provjerenim ispitom.
- **Veličina i prioritet:** M; čuvanje na uređaju prije lansiranja, prijenos i dio ispita uz lansiranje, ostali predmeti s njihovim ispitima.

### 12. Prijelaz s rezultata na skriptu i plan učenja

- **Danas:** Hrvatski vodi s lektire na poglavlje, a dva matematička gumba za skripte i bodove ne otvaraju ništa. Rezultat ispita ne predlaže promjenu plana učenja.
- **Cilj za učenika:** Iz lošeg zadatka dođem do točne lekcije i vratim se provjeriti znanje.
- **Kako treba raditi:**
  1. Rezultat izdvoji najviše tri teme, ne deset preporuka.
  2. Tema otvara točnu lekciju u skripti, uz razlog i procjenu trajanja.
  3. Nakon lekcije učenik dobiva pet zadataka iste teme i vraća se na pregled ispita.
  4. Jednom potvrdom može dodati te korake u postojeći plan. Vidi što se pomiče.
  5. Ako skripta nema lekciju, piše „lekcija još nije dostupna” i nudi se samo vježba.
  6. Napredak u nizu sprema se na račun. Drugi uređaj nastavlja isti korak, a bez veze dodavanje u plan čeka.
- **Bolje ideje:**
  - **Popravni krug: lekcija, zadaci, provjera (preporuka).** Tri koraka imaju jedan cilj i kraj, npr. „vrati 4 boda iz funkcija”. Sama poveznica na skriptu učeniku ostavlja da odluči što čitati i kad je gotov.
  - **Prvo provjeri treba li ti lekcija.** Krug počinje jednim sličnim zadatkom. Tko ga točno riješi, preskače čitanje. Ne troši vrijeme na gradivo koje je samo krivo pročitao.
  - **Plan pita, ne mijenja sam.** „Zamijeniti sutrašnje ponavljanje funkcijama?” Učenik zadržava kontrolu, a plan ne raste nakon svakog lošeg dana.
- **Po planu:** Gost: poveznica na prvo poglavlje, bez teme pogreške. Besplatan račun: poveznica na skriptu iz službenog odgovora i prva 3 pitanja vježbe. Standard: popravni krug i prijedlog za plan. Pro: AI objašnjenje uz lekciju.
- **Treba prije toga:** Iste oznake tema u ispitima i skriptama (skripte#72 daje raspored poglavlja), popravak dvaju gumba u matematici, način na koji plan prima prijedlog, bodovi u kalkulatoru tek nakon učenikove potvrde.
- **Gotovo je kad:** (1) svaka poveznica otvara postojeću lekciju, što provjerava automatski test; (2) povratak iz lekcije vodi na isti zadatak; (3) plan se ne mijenja bez potvrde; (4) nijedan gumb na rezultatu nije bez učinka.
- **Veličina i prioritet:** M; neispravni gumbi prije lansiranja, popravni krug uz lansiranje, plan kasnije.

### 13. Prijava pogreške u pitanju

- **Danas:** Nijedan ispit nema gumb za prijavu. Prijem prijave na poslužitelju i tablica postoje, a pregled za administratora je u administracija#7.
- **Cilj za učenika:** Ne sumnjam u svoje znanje zbog lošeg zadatka i vidim da je prijava imala učinak.
- **Kako treba raditi:**
  1. Tijekom ispita učenik može samo označiti „provjeri poslije”. Sat teče i ništa ga ne prekida.
  2. U pregledu nakon predaje bira vrstu: netočno, nejasno, zastarjelo, pravopis, prikaz ili drugo. Može dodati kratku poruku bez osobnih podataka.
  3. Prijava sama prenosi predmet, rok i zadatak.
  4. Učenik odmah vidi potvrdu. Bez veze prijava čeka na uređaju i može se povući prije slanja.
  5. Administrator uspoređuje zadatak s knjižicom i službenim ključem, zatim ispravlja ili zatvara prijavu s razlogom.
  6. Ispravak ključa ponovno računa rezultate. Obavijest dobivaju svi kojima su se bodovi promijenili, a ne samo osoba koja je prijavila.
  7. Bez prijava nema praznog ekrana za učenika. Oznaka spremna za slanje vidi se samo na uređaju na kojem je stavljena.
- **Bolje ideje:**
  - **Provjereni ispravak vidljiv uz zadatak (preporuka).** „Ključ ispravljen 12. 1., prije B, sada C”, uz izvor. Učenik vidi da se pogreške rješavaju i ne uči po starom odgovoru.
  - **Možda nije pogreška zadatka.** Prije slanja prijave „netočno” prikaže se službeni odgovor i objašnjenje, ako učenik ima pravo na njih. Dio nesporazuma riješi se odmah, a administrator dobiva manje lažnih prijava.
  - **Sam traži sumnjive zadatke.** Zadatak koji većina dobrih rješavača promaši ide administratoru na provjeru i bez prijave. Pravilo vrijedi tek uz dovoljno rezultata; učeniku se ne prikazuje kao dokazana pogreška.
- **Po planu:** Jednako za besplatan račun, Standard i Pro. Gost može prijaviti problem s prikazom, jer rješenja ne vidi. Kvaliteta zadatka ne naplaćuje se.
- **Treba prije toga:** Spajanje gumba s postojećim prijemom u modulu `server`, administracija#7, jedinstvena oznaka zadatka, preračun iz ispiti#18, obavijest u aplikaciji.
- **Gotovo je kad:** (1) prijava iz svakog predmeta otvara točan zadatak administratoru; (2) ispravak jednog ključa mijenja sve pogođene rezultate jednom; (3) zadatak s potvrđenom pogreškom ne boduje se dok nije ispravljen; (4) zapis prijave ne sadrži ime ni račun; zato se osobni status prijave ne obećava.
- **Veličina i prioritet:** S za gumb i prijavu, M za preračun i obavijest; prije lansiranja, traženje sumnjivih zadataka kasnije.

## Što spojiti ili izbaciti

- **Spojiti:** dnevni izazov, prilagođeni skup, trening i zagrijavanje postaju jedna „Vježba”. Tri izračuna spremnosti postaju jedan.
- **Izbaciti:** postotak izgleda za ocjenu, ocjenu iz neocijenjenog ispita i poruke koje jamče prolaz.
- **Ne širiti na nove predmete:** ispit složen iz raznih rokova pod vremenom. Djeluje kao službeni, a trajanje i bodovi nisu usporedivi. Ostaje samo obična vježba.

## Ideje koje povezuju više funkcija

1. **Jedna pogreška, jedan put.** Pogreška iz ispita postaje lekcija, zatim parnjak iz drugog roka, pa ponavljanje na nadzornoj ploči. Zatvara se na jednom mjestu i nestaje svugdje.
2. **Rok sačuvan za generalnu probu.** Stranica predmeta, vježba, ispit gosta i plan učenja poštuju istu oznaku. Tri tjedna prije mature učenik dobiva ispit koji stvarno mjeri znanje.
3. **Dostupni bodovi kao zajednički jezik.** Rezultat, statistika, plan i kalkulator govore o istim bodovima. Prednost dobiva predmet i tema koji najviše pomažu odabranom studiju.
4. **Ispravak koji stigne do svih.** Prijava mijenja zadatak, bodove, usporedbu i lekciju. Učenik dobiva jednu poruku s razlogom.

## Odluke

Vlasnik je 26. 12. 2026. prihvatio sve preporuke u nastavku. Izrada počinje nakon ispita i skripti.

1. **Teče li sat nakon izlaska iz ispita?** Preporuka: da, isto u svim predmetima. Jedna prijavljena stanka do 15 minuta može se dodati kasnije, uz oznaku i bez usporedbe.
2. **Ako gost riješi ispit pa otvori račun, je li sljedeća predaja istog ispita službena?** Preporuka: ne. Zadaci su već viđeni, pa je taj rok na računu vježba. Zato ispit gosta ne smije biti najnoviji rok.
3. **Smije li aplikacija prikazati ocjenu kad esej ili drugi dio nije ocijenjen?** Preporuka: ne. Prikazati bodove i raspon s oznakom „procjena”. To vrijedi i za gosta.
4. **Što od pogrešaka ostaje besplatno?** Preporuka: službeni odgovor, točno ili netočno i drugi pokušaj. Objašnjenja, prioriteti, ponavljanje i popravni krug su Standard.
