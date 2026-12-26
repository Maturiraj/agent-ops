# Skripte, atlas i formule: razrada funkcija

Stanje koda: glavne grane 26. 12. 2026. Moduli: `skripte`, `atlas`, `formule`. Odobreno 26. 12. 2026. Izgled se ovdje ne spominje.

**Glavna misao:** skripta danas završava kad učenik dođe do dna stranice. Treba završiti kad gradivo zna i drugi dan, bez gledanja u tekst. Zato svako poglavlje ima isti trag na računu: otvoreno, provjereno, zapamćeno.

**Jedna važna činjenica iz koda:** napredak čitanja danas se ne sprema na račun ni za jedan predmet. Za višu matematiku postoji tablica i kod za spremanje, ali nijedno poglavlje ne šalje podatak. Ploča tu tablicu čita, pa „Nastavi skriptu” nema iz čega nastati.

**Tri stanja poglavlja, ista za sve funkcije niže:**

| Stanje | Kada nastaje |
|---|---|
| Otvoreno | učenik je počeo čitati |
| Provjereno | riješio je kviz ili vježbu poglavlja, uz bilo koji rezultat |
| Zapamćeno | barem jedan dan poslije točno je odgovorio na ponovljena pitanja |

Samo čitanje nikad ne daje „zapamćeno”. Predmet sam bira kako stanje prikazuje i koje vježbe ga daju.

## 1. Početni ekran skripti

- **Danas:** naslov, jedna rečenica i popis šest objavljenih predmeta. Isti je za svakoga, bez obzira na to što je učenik čitao ili polaže.
- **Cilj za učenika:** u pet sekundi zna što sada otvoriti i koliko će trajati.
- **Kako treba raditi:**
  1. Na vrhu je jedan prijedlog: nastavak zadnjeg poglavlja s imenom dijela i preostalim vremenom.
  2. Ispod je pitanje „Koliko imaš vremena?” s odgovorima 5, 15 i 40 minuta. Odgovor mijenja prijedlog.
  3. Slijede predmeti koje učenik polaže, s brojem zapamćenih i otvorenih poglavlja. Ostali su iza jedne poveznice.
  4. Prazno stanje: učenik bira predmete i dobiva prvo poglavlje najbližeg ispita. Gost vidi sve predmete i prvo poglavlje svakog.
  5. Bez veze se prikazuje zadnje poznato stanje uz napomenu kad je osvježeno. Događaji se šalju kad se veza vrati.
  6. Na drugom uređaju prijedlog dolazi s računa. Ako su oba uređaja imala napredak, spaja se, a ništa se ne briše.
- **Bolje ideje:**
  - **Prijedlog prema vremenu (preporuka).** Za 5 minuta nudi ponavljanje, za 15 jedan dio poglavlja s provjerom, za 40 cijelo poglavlje. Pomaže jer umoran učenik ne odustaje zbog gradiva, nego zbog odluke odakle početi.
  - **Dovrši prije novog.** Ako su tri poglavlja istog predmeta otvorena, a nijedno provjereno, prijedlog je kviz jednog od njih. Sprječava osjećaj da se puno čitalo, a ništa ne zna.
  - **Dva dana do ispita.** Dva dana prije službenog datuma predmeta ne nudi se novo gradivo. Nude se vlastita kartica za ispit, česte pogreške i službena pravila: trajanje, dijelovi i dopuštena pomagala. Smanjuje paniku i učenje naslijepo u zadnji čas.
- **Po planu:** gost vidi predmete i prvo poglavlje. Besplatan račun, Standard i Pro imaju isti ekran, jer su skripte besplatne. Standard dodatno vidi prijedlog iz slabe teme u ispitima.
- **Treba prije toga:** zapis napretka na računu; isti odabir predmeta kao dashboard#5; procijenjeno trajanje svakog poglavlja, označeno kao procjena; pravilo da isti prijedlog daju skripte i ploča.
- **Gotovo je kad:** učenik s tri otvorena poglavlja u najviše dva dodira dođe na mjesto gdje je stao; ploča i skripte predlažu isto; novi račun nema praznih brojki; prekid veze ne vraća popis na nulu.
- **Veličina i prioritet:** M; uz lansiranje. Dio „dva dana do ispita” kasnije, prije lipnja.

## 2. Popis poglavlja predmeta

- **Danas:** poglavlja su grupirana po cjelinama, s naslovom i opisom. Nema oznake pročitanog. Geografija ima trajanje i broj zadataka po području iz kataloga, a hrvatski uz svako poglavlje vodi i na vježbe.
- **Cilj za učenika:** vidi što već zna, što je veće na ispitu i što smije preskočiti.
- **Kako treba raditi:**
  1. Uz poglavlje stoje stanje, trajanje i zahtjevi kataloga koje pokriva.
  2. Iznad popisa piše službeni sastav ispita: dijelovi, trajanje i bodovi, s poveznicom na katalog.
  3. Učenik bira redoslijed: prema gradivu ili „najviše dobivam”.
  4. Jedno poglavlje ima oznaku sljedećeg koraka i kratko obrazloženje.
  5. Prazno stanje nudi kratku provjeru cijelog predmeta. Preskakanje je uvijek moguće.
  6. Razina A ili B pamti se na računu, pa se ne bira svaki put. Promjena razine ne briše napredak.
- **Bolje ideje:**
  - **Provjeri što već znaš (preporuka).** Po dva autorska pitanja iz svakog poglavlja. Gdje su oba točna, piše „vjerojatno znaš, provjeri kvizom”. Učenik koji kasni ne troši tjedan na gradivo iz drugog razreda koje već zna. Kvizovi već postoje, treba samo odabir pitanja.
  - **Redoslijed „najviše dobivam”.** Spaja službeni udio područja u ispitu i učenikovo stanje. Udio se prikazuje samo ako piše u katalogu ili je izbrojen u službenim ispitima iz baze, uz navedene rokove. Bez toga se ovaj redoslijed za predmet ne nudi.
  - **Što moraš znati prije ovoga.** Poglavlje navodi najviše dva prethodna. Ako učenik padne na derivacijama zbog potencija, popis ga vraća na potencije. Najviše vrijedi u matematici, fizici i kemiji.
- **Po planu:** gost vidi cijeli popis, a otvara prvo poglavlje. Svi računi vide sva poglavlja i stanje. Standard dodaje podatke iz svojih ispita po temama.
- **Treba prije toga:** veza poglavlja i zahtjeva kataloga (funkcija 9); prijavna datoteka predmeta iz dogovora; zapis napretka; oznaka prethodnih poglavlja koju određuje autor predmeta.
- **Gotovo je kad:** svaki prikazani udio ima izvor i rok; osvježavanje ne vraća na odabir razine; provjera od najviše 30 pitanja može se prekinuti i nastaviti; nijedno poglavlje „u izradi” nije vidljivo.
- **Veličina i prioritet:** M; popis sa stanjem uz lansiranje, provjera predznanja odmah nakon toga, redoslijed po dobitku kasnije.

## 3. Čitanje poglavlja i nastavak

- **Danas:** poglavlja rade i imaju svoje kartice, a matematika, hrvatski, engleski, sociologija i geografija dio stanja pamte samo u tom pregledniku. Kad učenik otvori poglavlje s popisa (osim u hrvatskom), adresa se ne mijenja, pa osvježavanje ne vraća na to poglavlje.
- **Cilj za učenika:** stane kad mora i sutra nastavi na istom mjestu, a zna što je iz pročitanog ostalo.
- **Kako treba raditi:**
  1. Svako poglavlje i svaki dio imaju stalnu adresu, pa rade povratak, osvježavanje i dijeljenje.
  2. Dio traje 5 do 8 minuta i završava jednim pitanjem bez pogleda na tekst.
  3. Mjesto se sprema na kraju svakog dijela i pri izlasku. „Dovršeno” se ne dobiva pomicanjem do dna.
  4. Kod povratka se prvo pita jedno pitanje iz prošlog dijela, zatim se otvara nastavak. Pitanje se može preskočiti.
  5. Bez veze učenik nastavlja otvoreno poglavlje. Ako se novo ne učita, vidi gumb za ponovni pokušaj i zadnje spremljeno poglavlje.
  6. Na drugom uređaju piše: „Na mobitelu si stigao do dijela 4. Nastaviti ondje?” Mjesto se ne mijenja bez pitanja.
  7. Kad gost napravi račun, napredak prvog poglavlja prelazi na račun.
- **Bolje ideje:**
  - **Povratak kroz pitanje (preporuka).** Nastavak počinje prisjećanjem, a ne traženjem retka. Prisjećanje učvršćuje znanje više od ponovnog čitanja, a traje 20 sekundi.
  - **Dvije duljine istog poglavlja.** Puna, i kratka od 5 minuta s onim što se mora znati. Kratka služi za ponavljanje i zadnji tjedan, ne kao zamjena. Piše je autor predmeta, ne automatski.
  - **Gumb „Ovdje sam zapeo”.** Učenik označi odlomak. Odmah vidi drugi primjer ako postoji, a odlomak ide u ponavljanje. Zbroj oznaka bez imena pokazuje autoru gdje je objašnjenje loše. Bolje je to od općih ocjena poglavlja.
  - **Poglavlje za put.** Učenik unaprijed spremi jedno poglavlje i njegov kviz za rad bez interneta. Korisno učenicima koji putuju.
- **Po planu:** gost čita prvo poglavlje i nastavlja u istom pregledniku. Svi računi čitaju sve i nastavljaju na svakom uređaju. Pro uz „Ovdje sam zapeo” može pitati AI profesora, a poruka ulazi u 150 mjesečno.
- **Treba prije toga:** zapis napretka za poglavlja; dopuna dogovora: uz događaj „otvoreno” i oznaka dijela; stalne oznake dijelova koje preživljavaju ispravak teksta. Izrada iz podataka u skripte#72 pomaže, ali podjela na obitelji predmeta više ne vrijedi.
- **Gotovo je kad:** učenik na mobitelu stane na četvrtom dijelu, a na računalu nastavi na četvrtom; osvježavanje ostaje u poglavlju u svim predmetima; ispravak teksta ne gubi mjesto; dva sata rada bez veze stigne na račun bez dvostrukih zapisa.
- **Veličina i prioritet:** L; stalna adresa i spremanje prije lansiranja, kratka verzija po predmetima, poglavlje za put kasnije.

## 4. Pretraga kroz skripte

- **Danas:** ne postoji. Pretraga postoji samo u formulama, i to unutar odabranog predmeta.
- **Cilj za učenika:** u ispitu naiđe na nepoznat pojam i za deset sekundi dođe do objašnjenja, a ne do naslova poglavlja.
- **Kako treba raditi:**
  1. Jedno polje traži kroz sve objavljene predmete. Predmet iz kojeg je učenik došao ima prednost.
  2. Rezultat piše što je: objašnjenje, riješeni primjer, česta pogreška, formula ili vježba, s dvije rečenice teksta.
  3. Dodir vodi na točan dio poglavlja.
  4. Radi bez dijakritika, s padežima i drugim nazivima, npr. „tg” i „tan”.
  5. Prije upisa vide se zadnje tražene riječi na tom uređaju i pojmovi zadnjeg poglavlja.
  6. Bez rezultata nudi najbliže pojmove i popis poglavlja. Bez veze traži samo po naslovima i pojmovniku.
- **Bolje ideje:**
  - **Traži iz pitanja (preporuka).** U pregledu predanog ispita učenik označi riječ i otvori objašnjenje uz pitanje, a poslije se vrati. Tada je pojam potreban i najlakše se pamti.
  - **Razlika između sličnih pojmova.** Upit „metafora ili usporedba” ili „brzina ubrzanje” daje kratku usporedbu ako ju je autor napisao. Učenici bodove često gube jer miješaju bliske pojmove.
  - **Popis onoga čega nema.** Česti upiti bez rezultata spremaju se bez veze s učenikom i postaju popis za autore. Skripta raste prema stvarnim pitanjima.
- **Po planu:** gost traži kroz sve naslove i pojmove, a otvara prvo poglavlje. Svi računi imaju punu pretragu. Nema AI-ja i nema novog troška. Tijekom službene predaje ispita pretraga iz pitanja je isključena.
- **Treba prije toga:** tekst poglavlja kao podaci ili popis dijelova izrađen iz sadašnjih poglavlja; stalne adrese dijelova; pojmovnik po predmetu.
- **Gotovo je kad:** 50 dogovorenih upita po predmetu daje pravi dio među prva tri; upit bez kvačica daje isti rezultat; na slabijem mobitelu rezultat je vidljiv unutar jedne sekunde; službeni odgovori se ne pojavljuju u rezultatima.
- **Veličina i prioritet:** M; naslovi i pojmovi uz lansiranje, puni tekst i traženje iz pitanja nakon toga.

## 5. Kratki kvizovi u poglavlju

- **Danas:** svaki predmet ima svoje kvizove, a mnogi i brze vježbe i kartice. Dio njih pamti povijest rezultata u pregledniku, a zajednički mini kviz kemije ne pamti ništa. Hrvatski kviz besplatnom računu staje nakon pet pitanja, što ispravlja skripte#93.
- **Cilj za učenika:** sazna što ne zna prije nego što mu to kaže matura.
- **Kako treba raditi:**
  1. Prije poglavlja tri pitanja za probu, bez ocjene. Poslije poglavlja pet do deset pitanja.
  2. Uz odgovor učenik bira „siguran sam” ili „pogađam”.
  3. Nakon svakog odgovora vidi zašto je točan točan i zašto je njegov privlačan, ali pogrešan. Poveznica vodi na odlomak.
  4. Rezultat i oznake pogrešnih pitanja idu na račun. Kviz se nastavlja na istom pitanju.
  5. Pogrešna i pogođena pitanja sutra se pojave u ponavljanju, pomiješana i s drukčijim redom odgovora.
  6. Bez veze kviz radi do kraja, a rezultat se šalje poslije jednom.
- **Bolje ideje:**
  - **Siguran ili pogađam (preporuka).** „Siguran i netočno” prvo ide na ponavljanje, a „pogađam i točno” ne računa se kao znanje. Otkriva krivo naučeno gradivo, koje je na maturi opasnije od nenaučenog.
  - **Tri pitanja prije čitanja.** Učenik promaši, pa zna što u tekstu tražiti. Pitanja se ponove na kraju i pokazuju pomak u istom sjedenju.
  - **Drugo pitanje o istoj stvari.** Nakon pogreške dolazi novi primjer, a ne isto pitanje. Dokazuje razumijevanje, a ne pamćenje slova odgovora.
- **Po planu:** gost rješava kviz prvog poglavlja, uz objašnjenja jer su dio skripte. Svi računi imaju sve kvizove skripte. Granica od tri pitanja vrijedi samo za vježbanje ispitnih pitanja. Roditelj vidi samo postotak.
- **Treba prije toga:** ispiti#25 za označene autorske kvizove; upis u postojeći zapis pokušaja, koji već prihvaća izvor „skripta” i ishod po pitanju; provjera da ploča i usporedba s drugima broje samo ispite; polje za sigurnost odgovora.
- **Gotovo je kad:** rezultat je vidljiv na drugom uređaju; pogrešno pitanje sutra je u ponavljanju; kviz iz skripte ne mijenja zadnji ispit ni usporedbu; svako pitanje ima obrazloženje i vezu na odlomak.
- **Veličina i prioritet:** M; spremanje rezultata uz lansiranje, sigurnost odgovora odmah nakon toga, pitanja prije čitanja po predmetima.

## 6. Vježbe uz odgovor i samoprocjena

- **Danas:** hrvatski ima 206 zadataka u 32 poglavlja, s uputom i oglednim odgovorom, a uz nekoliko zadataka „Obrazloži odgovor” i „Primijeni na novom primjeru”. Sve ostaje u pregledniku. Ogledni odgovor može se otvoriti na prazno polje, a oznaka „Svladano” nestaje kad se odgovor izmijeni.
- **Cilj za učenika:** nauči sam vidjeti što njegovu odgovoru nedostaje za puni broj bodova.
- **Kako treba raditi:**
  1. Učenik napiše odgovor ili izabere „Ne znam, pokaži mi”. Ta oznaka zadatak šalje u ponavljanje.
  2. Njegov i ogledni odgovor stoje zajedno.
  3. Umjesto jednog gumba „Svladano” označava dva do četiri elementa, npr. tvrdnja, dokaz iz teksta, objašnjenje.
  4. Aplikacija kaže koji element najčešće izostaje i daje jedan sljedeći korak.
  5. Učenik ispravi odgovor. Prva i druga verzija ostaju za usporedbu, a procjena se ne gubi pri pisanju.
  6. Bez veze sve radi u pregledniku. Tekst na drugom uređaju postoji samo ako učenik uključi spremanje teksta na račun; stanje i oznake prelaze uvijek.
- **Bolje ideje:**
  - **Procjena po elementima (preporuka).** „Fali mi dokaz iz teksta u 7 od 10 odgovora” je uputa. „Svladano 4 od 6” nije. Isti elementi kasnije služe za esej i duge odgovore iz fizike, povijesti i sociologije.
  - **Prvo ocijeni tuđi odgovor.** Učenik prije svojeg procijeni dva izmišljena odgovora: slab i dobar. Vlastitu pogrešku lakše vidi kad ju je već našao kod drugoga. Odgovore piše autor i označava ih kao primjere.
  - **Skrati odgovor.** Nakon točnog odgovora treba reći isto u najviše dvije rečenice. Na maturi vrijeme i prostor imaju granicu, a opširnost skriva neznanje.
  - **List za nastavnika.** Ispis pitanja, odgovora i vlastite procjene bez imena. Učenik dobiva stručno mišljenje, a aplikacija nema novi trošak.
- **Po planu:** gost ima vježbe prvog poglavlja. Svi računi imaju sve vježbe skripte i samoprocjenu. Pro može zatražiti AI prijedlog po istim elementima; ulazi u 150 poruka i uvijek je označen kao procjena.
- **Treba prije toga:** popravak oznake pri pisanju (malen, bez ovisnosti); elementi procjene za 206 zadataka, koje piše i pregleda nastavnik; dogovor o spremanju teksta, jer sadašnji dogovor kaže da tekst odgovora ne ide u napredak. skripte#68 donosi lekcije i vježbe na kojima se može graditi.
- **Gotovo je kad:** izmjena odgovora ne briše procjenu; učenik vidi najčešći element koji nedostaje; samoprocjena se nigdje ne prikazuje kao službeni bod niti ulazi u usporedbu; brisanje računa briše i spremljene odgovore.
- **Veličina i prioritet:** S za oznaku, prije lansiranja; M za elemente u hrvatskom, uz lansiranje; ostali predmeti kasnije.

## 7. Ponavljanje naučenog

- **Danas:** ne postoji preko poglavlja. Hrvatske vježbe nude samo povratak na zadatak označen s „Ponovi kasnije” u istom poglavlju. U modulu ispita postoji gotov izračun razmaka za ponavljanje, ali ga na zajedničkim ispitima ništa ne koristi, a matematika ima svoj. dashboard#6 dodaje „Danas ponovi” za ispite.
- **Cilj za učenika:** ono što je naučio u siječnju zna i u lipnju, uz pet minuta dnevno.
- **Kako treba raditi:**
  1. U jedan popis ulaze pogrešna pitanja iz kviza, zadaci „ponovi” i oznake „zapamti”. Učenik ne slaže kartice.
  2. Danas dobiva najviše deset stavki, pomiješanih iz svojih predmeta.
  3. Svaki predmet ponavlja na svoj način: matematika jednim korakom postupka, hrvatski djelom i dokazom, strani jezik rečenicom, povijest redoslijedom.
  4. Točno odgađa stavku, netočno je vraća sutra. Najduži razmak nikad ne prelazi datum ispita.
  5. Nakon stanke nema duga: vidi deset najvažnijih, a ostatak se tiho rasporedi.
  6. Prazno stanje kaže kada stiže prva stavka i nudi jedno poglavlje. Bez veze rade današnje stavke.
- **Bolje ideje:**
  - **Razmak prema datumu ispita (preporuka).** Obični sustavi ponavljanja nemaju kraj. Ovaj zna službeni datum, pa stavke zadnji put dolaze u tjednu prije ispita, a predmet nakon ispita nestaje s popisa.
  - **Povratak bez kazne.** Nakon deset dana stanke nema 140 zaostalih kartica. Takav broj je čest razlog zašto učenik zauvijek odustane.
  - **Izmiješani tipovi.** Dva slična postupka dolaze jedan za drugim bez naziva teme. Na maturi nitko ne kaže koju formulu treba, pa se vježba prepoznavanje.
- **Po planu:** gost nema trajno ponavljanje, ali vidi primjer iz prvog poglavlja. Svi računi ponavljaju gradivo skripti. Ponavljanje ispitnih pitanja prati pravila vježbanja: tri pitanja besplatno, sve uz Standard.
- **Treba prije toga:** funkcija 5; zajednički popis s dashboard#6, da ne nastanu dva; polja za sljedeći datum ponavljanja; provjereni službeni datumi.
- **Gotovo je kad:** ploča i skripte prikazuju isti popis; učenik nakon mjesec dana stanke vidi najviše deset stavki; pitanje riješeno na mobitelu ne pojavi se opet na računalu; nijedna stavka nije zakazana nakon ispita.
- **Veličina i prioritet:** M; uz lansiranje osnovni popis, vlastiti načini po predmetima kasnije.

## 8. Bilješke i označavanje

- **Danas:** ne postoje, osim zvjezdica i nekoliko polja za tekst u pojedinim poglavljima hrvatskog, samo u pregledniku.
- **Cilj za učenika:** iz sto stranica dobije jednu svoju stranicu koju stvarno pročita večer prije ispita.
- **Kako treba raditi:**
  1. Učenik označi rečenicu i bira značenje: „zapamti”, „ne razumijem” ili „za ispit”.
  2. „Zapamti” ide u ponavljanje, „ne razumijem” u popis za sutra, „za ispit” na karticu predmeta.
  3. Kartica predmeta ima ograničenu duljinu: jedna stranica. Kad je puna, nešto treba izbaciti.
  4. Vlastita bilješka ima do 200 znakova i stoji uz odlomak.
  5. Ako se tekst poglavlja ispravi, oznaka ostaje uz dio, a učenik vidi da je rečenica promijenjena.
  6. Bez veze se oznake čuvaju u pregledniku i šalju poslije. Ako je ista bilješka mijenjana na dva uređaja, čuvaju se obje.
- **Bolje ideje:**
  - **Jedna stranica za ispit (preporuka).** Ograničenje tjera na odabir, a odabir je učenje. Može se ispisati, zapisati rukom i ponijeti do vrata škole, ne u ispit.
  - **Svojim riječima.** Kad označi rečenicu „zapamti”, aplikacija traži da je kaže sam u jednom retku. Ako ne može, nudi „ne razumijem”. Označavanje bez prerade daje lažan osjećaj znanja.
  - **Oznaka koja nestaje.** „Ne razumijem” se ne briše ručno, nego nakon točnog odgovora na povezano pitanje. Popis se zato smanjuje znanjem.
- **Po planu:** gost može označavati, ali se čuva samo u tom pregledniku. Predlaže se da svi računi imaju oznake i jednu karticu po predmetu. Roditelj bilješke nikad ne vidi, ni sažetak.
- **Treba prije toga:** stalne oznake odlomaka; nova tablica s brisanjem i preuzimanjem podataka uz racuni#6 i #7; ponavljanje. Odluka za vlasnika, jer cjenik spremanje navodi uz Pro.
- **Gotovo je kad:** oznaka preživi ispravak poglavlja; kartica stane na jedan list pri ispisu; preuzimanje podataka sadrži bilješke, a brisanje računa ih briše; „zapamti” sutra je u ponavljanju.
- **Veličina i prioritet:** M; nakon lansiranja. Funkciju ne graditi bez ponavljanja, jer bi ostala mrtva zbirka. Zato funkcije 7 i 8 vrijedi voditi kao jednu cjelinu.

## 9. Veza poglavlja s ispitom i ishodima kataloga

- **Danas:** ispit iz hrvatskog vodi na poglavlje o djelu, a hrvatske vježbe nose šifre kataloga. Geografija uz poglavlje ima oznaku kataloga. Ostali predmeti nemaju vezu u oba smjera, a poveznice s ploče vode samo na početak predmeta.
- **Cilj za učenika:** nakon ispita zna točno koje poglavlje vraća izgubljene bodove, a nakon poglavlja vidi kako to izgleda na maturi.
- **Kako treba raditi:**
  1. Zajednički ključ je zahtjev iz službenog kataloga. Nose ga poglavlje, pitanje kviza i službeni zadatak.
  2. Nakon predaje ispita: „izgubio si 6 bodova u 2 poglavlja, oko 35 minuta”. Dodir vodi na dio, ne na početak predmeta.
  3. Nakon učenja nudi tri ispitna zadatka iste teme, a rezultat se uspoređuje s ranijim.
  4. Karta kataloga pokazuje za svaki zahtjev: nije otvoren, provjeren, zapamćen ili dokazan na ispitnom zadatku.
  5. Zadatak bez potvrđene veze ne dobiva nagađanu poveznicu. Piše „tema još nije povezana”.
  6. Bez veze ostaje zadnja karta. Poveznica s ispita radi na svakom uređaju.
- **Bolje ideje:**
  - **Povrat bodova (preporuka).** Pogrešni zadaci zbroje se po poglavljima i poredaju po izgubljenim bodovima i trajanju. Učenik umjesto ocjene 3 vidi izvediv popis za tjedan. Dobitak se piše kao „toliko si bodova izgubio”, nikad kao obećana ocjena.
  - **Čuvaj čist ispit.** Skripta ne prikazuje zadatak iz roka koji učenik još nije predao. Nudi zadatke iz predanih rokova ili kaže koji rok riješiti. Inače vježbanje pokvari prvu službenu predaju i usporedbu s drugima.
  - **Od zahtjeva do rečenice.** Zahtjev iz kataloga dobiva prijevod na učenički jezik: „Moraš znati ovo napraviti”, s primjerom. Službeni tekst ostaje uz njega.
  - **Razlika između kviza i ispita.** Ako učenik kviz rješava dobro, a ispitne zadatke iste teme loše, savjet nije novo čitanje, nego vježba zadataka. Tako se odvaja neznanje od nesnalaženja u zadatku.
- **Po planu:** gost ima vezu samo prema prvom poglavlju, bez pregleda pitanja. Besplatan račun nakon predaje vidi službene odgovore i poveznicu na poglavlje uz pitanje. Zbroj po temama i puno vježbanje ima Standard. Pro dodaje promjenu kroz vrijeme.
- **Treba prije toga:** tema i zahtjev uz svaki zadatak u bazi, dok ih baza nema; dogovorene šifre po predmetu; stalne adrese dijelova; spremanje ishoda po pitanju; filtrirani popis predanih rokova. ispiti#20 uvodi zajednički zapis ispita.
- **Gotovo je kad:** svaki povezani zadatak ima potvrdu autora predmeta; 20 nasumičnih poveznica po predmetu vodi na odlomak koji stvarno objašnjava zadatak; skripta nikad ne otkrije zadatak iz nepredanog roka; karta ne miješa razinu A i B.
- **Veličina i prioritet:** L; uz lansiranje hrvatski, matematika, engleski i fizika, ostali kako se podaci povezuju. Od svih funkcija ovdje ova najviše razlikuje aplikaciju od obične skripte.

## 10. Atlas i formule

- **Danas:** formule su otvorene svima za matematiku, fiziku, kemiju i biologiju, s pretragom unutar predmeta. Atlas je zaseban list samo za Pro, za višu matematiku: formule, zamke i primjer za 18 tema. Dio oznaka poglavlja u atlasu ne odgovara skripti, a obje stranice imaju integrale, za koje skripta kaže da nisu ishod u katalogu 2027.
- **Cilj za učenika:** pod pritiskom prepozna koju formulu treba, nađe je u službenoj knjižici i ispravno uvrsti.
- **Kako treba raditi:**
  1. Jedna funkcija „Formule” po predmetu i razini. Atlas postaje njezin prikaz „zamke i primjeri”, a stara adresa vodi onamo.
  2. Uz formulu piše: dobivaš je na ispitu, moraš je znati ili nije u katalogu. Oznaka dolazi iz službene knjižice ili kataloga za tu godinu.
  3. Dodir otvara značenje slova, jedinice, kada vrijedi, kada ne vrijedi, primjer i dio skripte.
  4. Učenik traži kroz sve predmete, po nazivu i po veličini koju treba izračunati, npr. „traži se brzina”.
  5. Formule ostaju dostupne bez veze nakon prvog otvaranja. Odabir predmeta i razine prelazi na drugi uređaj.
  6. Prazna pretraga nudi temu. Ako predmet nema provjeren popis, ne prikazuje se.
- **Bolje ideje:**
  - **Snađi se u knjižici (preporuka).** Kratka vježba: učenik dobije zadatak i mora naći formulu u rasporedu službene knjižice te reći što uvrštava. Ne treba učiti napamet ono što se dobiva, a vrijeme na ispitu često odlazi na traženje.
  - **Koju formulu trebam?** Tri zadatka bez rješavanja: samo odabir formule i razlog. Vježba odluku, koja je teža od računa, i traje tri minute.
  - **Provjera jedinica.** Uz fiziku i kemiju učenik slaže jedinice prije brojeva. Pogrešna jedinica često otkrije pogrešnu formulu i bez rješenja.
  - **Biologija nije popis formula.** Mitoza, Mendelovi omjeri i centralna dogma idu u kartice i ponavljanje predmeta. U formulama ostaje samo ono čime se računa.
- **Po planu:** gost vidi formule i jedan primjer vježbe, jer su formule i danas otvorene bez prijave. Svi računi dobivaju zamke, primjere i vježbe. Pro dodaje samo pitanje AI profesoru. Atlas kao razlog za Pro ne vrijedi zadržati: sadržaj je dio skripti, a skripte su besplatne.
- **Treba prije toga:** službene knjižice i katalozi za 2027. kao izvor; provjera nastavnika za sve formule; usklađene oznake poglavlja; poštivanje prava na službene materijale, pa se knjižica povezuje, a ne kopira bez dopuštenja.
- **Gotovo je kad:** svaka formula ima oznaku i izvor; nema dva popisa istih formula; poveznica iz formule vodi na točan dio skripte; niti jedan sadržaj izvan kataloga nije prikazan kao obvezan.
- **Veličina i prioritet:** S za spajanje pristupa i micanje pogrešnih oznaka, prije lansiranja; M za oznake iz knjižice, uz lansiranje; vježbe snalaženja prije lipnja.

## Ideje koje povezuju više funkcija

1. **Krug bodova.** Ispit pokaže izgubljene bodove, poveznica otvori dio skripte, kviz provjeri razumijevanje, ponavljanje ga vrati, a novi ispitni zadatak dokaže da je bod vraćen. Veže funkcije 3, 5, 7 i 9, ploču i ispite.
2. **Jedan popis za danas.** Ploča, skripte, plan učenja i ponavljanje čitaju isti popis od najviše tri zadatka. Četiri ekrana s četiri savjeta stvaraju stres.
3. **Čisti rokovi.** Svi moduli znaju koje rokove učenik još nije predao i nigdje ne pokazuju njihove zadatke. Vrijedi za skriptu, igru, pretragu i AI profesora.
4. **Tjedan pred ispit.** Aplikacija sama prelazi s učenja novog na jednu stranicu za ispit, ponavljanje pogrešaka, formule koje se moraju znati i službena pravila dana. Koristi samo podatke iz drugih funkcija.

**Redoslijed izrade:** stalne adrese i zapis napretka, spremanje kviza, popis sa stanjem i početni ekran, veza s ispitom, ponavljanje, pretraga, bilješke. Bez prva dva koraka ostalo se ne može napraviti dobro.

## Odluke

Vlasnik je 26. 12. 2026. prihvatio sve preporuke u nastavku. Izrada počinje nakon ispita i skripti.

| Pitanje | Preporuka |
|---|---|
| Jesu li kvizovi, vježbe i ponavljanje unutar skripte besplatni? | Da. To je dio „svih skripti”. Granica od tri pitanja i Standard vrijede samo za ispitna pitanja. |
| Što s atlasom? | Spojiti ga s formulama i otvoriti svim računima. Pro ostaje za AI i napredak kroz vrijeme. |
| Kome spremati bilješke i tekst odgovora? | Bilješke i jednu karticu po predmetu svim računima. Tekst odgovora na račun samo ako ga učenik sam uključi. |
| Smije li se dogovor za napredak dopuniti? | Da, s tri polja: dio poglavlja, sigurnost odgovora i datum ponavljanja. Tekst odgovora i dalje ne ulazi u napredak. |
