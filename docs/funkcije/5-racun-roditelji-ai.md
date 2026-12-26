# Račun, naplata, roditelji, AI i administracija

Područje: moduli racuni, pretplate, roditelji, naslovnica, preloader, ai-profesor, server i administracija. „Danas” je provjereno čitanjem koda, a ne pokretanjem aplikacije.

### 1. Prvi posjet, naslovnica i uvodni ekran
- **Danas:** Novi posjetitelj prvo prolazi uvodni ekran, pa naslovnicu od četrnaestak odjeljaka. Gumbi „Prijavi se”, „Odaberi plan” i „Počni besplatno” na uvodu samo ga zatvaraju, odabir najtežeg predmeta se gubi, a prijava na novosti javlja uspjeh iako ništa ne sprema.
- **Cilj za učenika:** U prvoj minuti riješiti jedno pravo pitanje i znati što dalje.
- **Kako treba raditi:**
  1. Naslovnica odmah pita: „Koji predmet te najviše brine?”
  2. Učenik dobiva jedno službeno pitanje iz tog predmeta, s navedenim rokom i godinom.
  3. Nakon odgovora vidi je li točno i dva sljedeća koraka: prvo poglavlje ili besplatni ispit tog predmeta.
  4. Odabrani predmet prati ga u skriptu, ispit i registraciju.
  5. Tko se vraća bez računa, vidi „Nastavi gdje si stao”. Prijavljeni učenik ide ravno na svoj početni ekran.
  6. Predmet bez spremnog pitanja vodi na prvo poglavlje. Ako veza pukne, odgovor ostaje na uređaju. Drugi uređaj bez računa počinje ispočetka i to jasno piše.
- **Bolje ideje:**
  - (preporuka) Pravo ispitno pitanje umjesto uvodnog ekrana. Učenik proizvod upozna rješavanjem, a ne čitanjem obećanja.
  - Ulaz prema situaciji: „imam pola godine”, „imam mjesec dana”, „samo računam bodove”. Svaki vodi na jednu postojeću funkciju, pa učenik ne mora poznavati aplikaciju.
  - Poveznica na točno pitanje koju učenik pošalje prijatelju. Prijatelj ga riješi bez računa, a preporuka među učenicima vrijedi više od oglasa.
  - Uz svaki predmet stvaran broj službenih ispita i poglavlja, iz popisa sadržaja. Učenik odmah vidi isplati li mu se ostati.
- **Po planu:** Gost: ogledno pitanje, prvo poglavlje i jedan ispit po predmetu. Besplatan račun, Standard i Pro preskaču naslovnicu i nastavljaju rad.
- **Treba prije toga:** Jedno provjereno pitanje po predmetu kojem je odgovor smio postati javan; ne smije biti iz ispita koji gost još može predati. PR-ovi naslovnica#9 do #13. preloader#6 i #9 otpadaju ako se uvodni ekran ukine.
- **Gotovo je kad:** (1) novi posjetitelj do prvog pitanja dođe u najviše dva dodira; (2) odabrani predmet je već odabran na sljedećem ekranu; (3) svaki gumb vodi onamo što piše; (4) nema pojma dana ni obećanja koje aplikacija ne ispunjava.
- **Veličina i prioritet:** M; prije lansiranja. **Zaseban uvodni ekran treba ukinuti**, a njegovo pitanje o predmetu preseliti na naslovnicu.

### 2. Registracija i prvih pet minuta
- **Danas:** Registracija traži ime, e-poštu i lozinku ili Google, zatim potvrdu e-pošte. Nakon toga učenik dolazi na početni ekran bez ijednog pitanja o predmetima, razini ili cilju, a na ekranu potvrde nema ponovnog slanja ni ispravka krive adrese.
- **Cilj za učenika:** Pet minuta nakon registracije imati svoje predmete i jedan završen mali zadatak.
- **Kako treba raditi:**
  1. Račun se nudi nakon prvog rezultata: „Spremi ovo i nastavi”.
  2. Učenik bira predmete i razine (A ili B gdje postoje). Obvezni predmeti su već ponuđeni.
  3. Zatim odgovara na dva pitanja koja smije preskočiti: koju ocjenu cilja i koliko dana tjedno može učiti.
  4. Odmah dobiva jedan zadatak od desetak minuta iz predmeta koji ga najviše brine.
  5. Napredak iz prvog poglavlja prelazi na račun. Ispit koji je riješio kao gost prikazuje se kao probni i ne postaje službeni.
  6. Potvrda e-pošte ide kodom, uz „pošalji ponovno” i „promijeni adresu”. Kod se može upisati i na drugom uređaju.
  7. Ako veza pukne, uneseno ostaje. Svaki korak se sprema na račun, pa se na drugom uređaju nastavlja na istom pitanju.
- **Bolje ideje:**
  - (preporuka) Prvi zadatak kao završetak registracije. Učenik koji nešto završi prvi dan ima razlog vratiti se sutra.
  - „Što te dovelo danas?” s tri odgovora: test u školi, matura, upis. Aplikacija nudi drugačiji prvi korak, jer učenik s testom u petak ne treba godišnji plan.
  - Odabir točnog vremena i mjesta učenja: „uto i čet nakon škole”. Konkretan dogovor lakše se održi od općeg cilja, a isti se dani koriste za podsjetnik.
- **Po planu:** Gost rezultat vidi, ali ga ne može spremiti. Besplatan račun, Standard i Pro prolaze isti početak; plan se nudi tek kad učenik dođe do granice.
- **Treba prije toga:** Zajednički zapis pokušaja i napretka te zapis odabranih predmeta i razina na računu. racuni#5 i #8.
- **Gotovo je kad:** (1) napredak iz prvog poglavlja vidljiv je nakon registracije; (2) prekinuta registracija nastavlja se na drugom uređaju; (3) krivu adresu učenik ispravi bez pomoći; (4) mjeri se udio novih računa koji u prvom posjetu završe zadatak.
- **Veličina i prioritet:** L; prije lansiranja (jezgra: predmeti, prijenos i prvi zadatak), ostalo uz lansiranje.

### 3. Prijava i oporavak računa
- **Danas:** Prijava radi lozinkom i Googleom te vraća učenika na traženu stranicu. Istekla poveznica za novu lozinku nema gumb za novu, nepoznate greške izlaze na engleskom, a učenik koji ima samo Google prijavu to ne sazna.
- **Cilj za učenika:** Vratiti se na isti zadatak za manje od pola minute, i kad zaboravi lozinku.
- **Kako treba raditi:**
  1. Aplikacija na uređaju pamti zadnji način prijave i nudi ga prvog: „Zadnji put: Google”.
  2. Nakon prijave učenik se vraća na točno pitanje ili odlomak.
  3. Oporavak ide kodom iz e-poruke. Istekli ili iskorišteni kod nudi novi jednim dodirom.
  4. Poruka za oporavak navodi kako se račun prijavljuje, pa učenik s Googleom ne traži lozinku koju nema.
  5. Ako sesija istekne usred ispita, odgovori ostaju na uređaju i spremaju se nakon prijave istim računom.
  6. Bez veze piše „Nema veze”, a ne „Pogrešna lozinka”.
- **Bolje ideje:**
  - (preporuka) Prijava usred rada bez gubitka: kratka potvrda preko otvorenog ispita. Gubitak odgovora je najgori mogući trenutak za učenika u stresu.
  - Prijava s drugog uređaja: mobitel na kojem je učenik prijavljen odobri prijavu na školskom računalu. Tada ne upisuje lozinku na tuđem računalu.
  - „Ovo je zajedničko računalo”: odjava nakon rada i brisanje lokalnih zapisa. Korisno u školi i knjižnici.
- **Po planu:** Jednako za sve račune. Gost se ne prijavljuje.
- **Treba prije toga:** racuni#4 i #5; spremanje nedovršenog pokušaja u ispitima.
- **Gotovo je kad:** (1) povratak vodi na isto pitanje; (2) istekli kod ima jedan jasan nastavak; (3) sve greške su na hrvatskom; (4) istek sesije usred ispita ne gubi nijedan odgovor.
- **Veličina i prioritet:** M; prije lansiranja. Odobrenje drugim uređajem kasnije.

### 4. Izvoz i brisanje računa
- **Danas:** Baza je spremna, a otvoreni PR-ovi dodaju izvoz svih podataka u jednu datoteku i brisanje uz ponovnu prijavu i kod iz e-poruke. Izvoz je cjelovit, ali učeniku nečitljiv.
- **Cilj za učenika:** Otići kad želi i ponijeti svoj rad, bez straha da će slučajno izgubiti sve.
- **Kako treba raditi:**
  1. „Moji podaci” nudi čitljiv sažetak i potpunu datoteku.
  2. Prije brisanja piše točno što nestaje: broj ispita, bilješke, veza s roditeljem, obiteljski plan i njegov utjecaj na druge.
  3. Aktivna pretplata se rješava prvo, s datumom do kojeg je plaćena.
  4. Ponudi se pauza kao jednako vidljiv izbor, bez nagovaranja.
  5. Brisanje traži kod. Nakon njega stiže potvrda na e-poštu.
  6. Ako odgovor izostane, piše kako provjeriti ishod. Drugi uređaji se odjavljuju, a lokalni zapisi brišu pri sljedećem otvaranju.
  7. Račun bez aktivnosti dobiva kratak izvoz i jednako jednostavno brisanje.
- **Bolje ideje:**
  - (preporuka) Pauza računa: prestaju poruke, uvid roditelja i obnova pretplate, a rad ostaje. Dobro za učenika koji se vraća na jesenski rok.
  - Sažetak za kraj mature: ispiti, ocjene i napredak po temama za ispis. Učenik dobiva trajnu korist, a ne samo tehničku datoteku.
  - Brisanje po dijelovima, primjerice samo AI razgovora ili samo jednog predmeta. Često je to ono što učenik zapravo želi.
- **Po planu:** Izvoz i brisanje jednaki su za sve račune i nikad se ne naplaćuju. Gost briše podatke na uređaju.
- **Treba prije toga:** racuni#6 i #7, uz već pripremljenu izmjenu baze. Pauza traži novo stanje računa.
- **Gotovo je kad:** (1) test potvrđuje da nijedna tablica s podacima učenika nije izostavljena; (2) brisanje jednog člana ne briše tuđi račun; (3) otkazana pretplata se više ne naplaćuje; (4) lokalni zapisi ne prelaze na sljedeći račun.
- **Veličina i prioritet:** M; izvoz i brisanje prije lansiranja, pauza uz lansiranje, sažetak prije srpnja.

### 5. Odabir plana, kupnja, promjena, otkazivanje i neuspjela naplata
- **Danas:** Naplata je isključena, a ponuda postoji na dvije odvojene stranice s različitim popisima. Na jednoj su i stavke koje ne postoje. Kod neuspjele naplate plan se odmah gubi, a korisnik ne dobiva poruku.
- **Cilj za učenika:** Platiti samo ono što mu treba i uvijek znati što će se naplatiti.
- **Kako treba raditi:**
  1. Jedna stranica planova, s jednim popisom prava koji vrijedi i za provjeru pristupa.
  2. Na granici učenik vidi što točno dobiva za taj zadatak i najjeftiniji plan koji to sadrži.
  3. Nakon plaćanja vraća se na isto pitanje. Dok potvrda stiže, piše „Uplata se provjerava”, bez ponovnog plaćanja.
  4. Prelazak sa Standarda na Pro prije potvrde pokazuje iznos za danas i sljedeći datum.
  5. Otkazivanje je u dva koraka. Pristup traje do plaćenog datuma, a spremljeni rad ostaje.
  6. Neuspjela naplata: poruka platitelju, rok za ispravak i pristup koji u tom roku ostaje. Ispit u tijeku nikad se ne prekida.
  7. Prekid veze ili drugi uređaj uvijek čitaju stanje s računa.
- **Bolje ideje:**
  - (preporuka) „Pošalji roditelju”: učenik pošalje poveznicu s planom, cijenom i onim što mu treba. Roditelj plati sa svog uređaja, a pristup dobiva učenik. Učenik često želi, a roditelj plaća.
  - Iskren izračun do mature: devet mjeseci plaćanja jeftinije je od godišnjeg plana (Standard 44,91 €, Pro 89,91 €), a od desetog je godišnji povoljniji. Takav savjet gradi povjerenje.
  - Preporuka prema stvarnom radu: „ovaj mjesec si 6 puta zatražio objašnjenje”. Ako mu plan ne treba, piše i to.
  - Obnova koja staje nakon zadnjeg ispita, uz mogućnost produljenja za jesenski rok. Učenik ne plaća mjesece koje ne koristi.
- **Po planu:** Gost vidi ponudu i prvo stvara račun. Besplatan račun kupuje. Standard prelazi na Pro. Pro mijenja razdoblje ili otkazuje. Smanjenje plana vrijedi od sljedećeg razdoblja.
- **Treba prije toga:** pretplate#13, naslovnica#10 i #11, roditelji#10, zapis zahtjeva roditelju i zapis roka nakon neuspjele naplate. Naplata i dalje ima samo naknadu postojećeg pružatelja.
- **Gotovo je kad:** (1) cijena i prava jednaki su na svakom mjestu; (2) povratak je na isto pitanje; (3) neuspjela, zakašnjela i dvostruka potvrda imaju test; (4) platitelj dobije poruku prije gubitka pristupa.
- **Veličina i prioritet:** L; prije uključivanja naplate. Stranice **/pro i /pretplata treba spojiti u jednu**.

### 6. Povezivanje roditelja i učenikov nadzor
- **Danas:** Roditelj ili učenik šalje jednokratan poziv koji vrijedi sedam dana. Učenik prije prihvaćanja čita što roditelj vidi, a otvoreni PR dodaje popis roditelja i ukidanje uvida bez gubitka plana. Postoji i stari put povezivanja na koji učenik nema gdje odgovoriti.
- **Cilj za učenika:** Točno znati što roditelj vidi i moći to promijeniti bez svađe oko plana.
- **Kako treba raditi:**
  1. Učenik ili roditelj šalje poziv. Vrijedi samo jedan način povezivanja.
  2. Prije pristanka učenik vidi stvaran pregled onoga što bi roditelj danas vidio.
  3. Pristanak na uvid odvojen je od zajedničkog plana.
  4. Na računu stoji „Tko vidi moj napredak”, od kada i što.
  5. Učenik može ukinuti uvid odmah. Roditelj vidi samo „Uvid nije uključen”, bez razloga.
  6. Istekao poziv nudi novi. Bez veze se ništa ne prikazuje kao prihvaćeno, a stanje je isto na svim uređajima.
- **Bolje ideje:**
  - (preporuka) Pregled „Vidi kao roditelj”, dostupan učeniku u svakom trenutku. Uklanja sumnju, pa će učenik lakše pristati.
  - Kratak obiteljski dogovor: učenik predloži tjedni cilj, a roditelj potvrdi kako pomaže. Razgovor počinje od dogovora, a ne od nadzora.
  - Najava prvog izvještaja nakon povezivanja. Učenik ima tjedan dana prije nego što roditelj vidi prve podatke, pa nema neugodnog iznenađenja.
- **Po planu:** Gost ne može povezati račun. Povezivanje, pregled i ukidanje besplatni su na svim planovima. Pro dodaje tjedne izvještaje.
- **Treba prije toga:** racuni#9, server#23 i uklanjanje starog puta. Odluka o obiteljskom Pro planu (dolje).
- **Gotovo je kad:** (1) učenikov pregled i roditeljev portal pokazuju iste podatke; (2) ukidanje uvida vrijedi odmah i ne mijenja plan; (3) odgovori, bilješke i AI razgovori nikad se ne prikazuju; (4) postoji samo jedan put povezivanja.
- **Veličina i prioritet:** M; uz lansiranje, a ukidanje uvida prije lansiranja.

### 7. Roditeljski portal
- **Danas:** Portal pokazuje aktivnost, napredak i rezultate zadnjih dana. Uvidi, obavijesti i preporuke ponavljaju iste podatke. „Ukupni napredak” je izmišljena mješavina četiri postotka s oznakom rizika, a poruka da nema padova ne počiva na podacima.
- **Cilj za učenika:** Imati roditelja koji pomaže, a ne ispituje.
- **Kako treba raditi:**
  1. Jedan pregled odgovara na tri pitanja: uči li redovito, što mu ide teže i kako mogu pomoći.
  2. Aktivnost su dani učenja i završene cjeline. Službeni ispiti prikazuju se ocjenom, a vježbe samo postotkom.
  3. Zaključak se daje tek kad ima dovoljno podataka. Inače piše „Još nema dovoljno podataka”.
  4. Umjesto oznake rizika stoji jedan prijedlog razgovora ili pomoći.
  5. Tjedni izvještaj učenik prvi vidi i može dodati rečenicu. Zatim ide roditelju.
  6. Više djece ima odvojene preglede. Bez veze vidi se zadnje stanje s datumom, a na drugom uređaju isto stanje s računa.
- **Bolje ideje:**
  - (preporuka) Izvještaj s učenikovom rečenicom: „Ovaj tjedan sam bio bolestan”. Brojka bez konteksta stvara svađu, a s kontekstom razgovor.
  - Pitanje za stol: jedno lako pitanje iz teme koju učenik uči, s odgovorom za roditelja. Učenik gradivo ponovi objašnjavajući ga. Koristi samo provjereno, ne i neotkriveno ispitno pitanje.
  - „Kako pomoći bez znanja predmeta”: dogovoriti mir, prijevoz, dan odmora ili rok prijave. Većini roditelja to je stvarno izvedivo.
  - Tiho razdoblje prije ispita: nema novih brojki, samo termin i praktična pomoć. Time portal ne diže pritisak u najgorem tjednu.
- **Po planu:** Gost vidi izmišljen, jasno označen primjer. Uz besplatan i Standard račun roditelj ima osnovni uvid. Uz Pro dobiva tjedni izvještaj i napredak kroz vrijeme.
- **Treba prije toga:** server#23, roditelji#10, zajednički zapis pokušaja i pouzdan rezultat ispita. Tjedna pošta može tražiti veći plan slanja, što je novi trošak.
- **Gotovo je kad:** (1) nema zajedničkog postotka ni ocjene rizika; (2) svaka tvrdnja ima podatak iza sebe; (3) prazan račun ne piše da je sve u redu; (4) učenik vidi svaki izvještaj prije roditelja.
- **Veličina i prioritet:** L; osnovni uvid uz lansiranje, tjedni izvještaj prije naplate Pro plana. Stranice **uvidi, obavijesti i preporuke treba spojiti u pregled**, a gumb za stručnjaka bez radnje ukloniti.

### 8. AI profesor
- **Danas:** Razgovor je dostupan uz Pro, ali nestaje osvježavanjem, ne zna učenikove greške i najčešće odmah daje cijelo objašnjenje. Na užem zaslonu nema odabira predmeta. Baza znanja s izvorima i provjerenim odgovorima pripremljena je u otvorenom PR-u, isključena.
- **Cilj za učenika:** Nakon razgovora sam riješiti sličan zadatak.
- **Kako treba raditi:**
  1. Ulaz je konkretan: „Pitaj o ovome” uz grešku iz predanog ispita ili odlomak skripte.
  2. AI prvo pita što je učenik pokušao, zatim daje mali trag, pa sljedeći korak. Cijelo rješenje slijedi kad ga učenik zatraži.
  3. Svaki predmet ima svoj način: postupak u matematici, uzrok i posljedica u povijesti, dokaz iz teksta u hrvatskom, pravilo i primjer u jeziku.
  4. Tvrdnja iz gradiva ima izvor koji se otvara na točnom odlomku. Bez izvora AI to kaže.
  5. Pitanje iz ispita koji učenik još nije predao ostaje zaključano.
  6. Na kraju slijedi jedan sličan zadatak bez pomoći. Njegov ishod se bilježi kao vježba.
  7. Povijest je po predmetu i dostupna na svim uređajima. Prekinut odgovor nudi nastavak, bez druge potrošnje. Prazan početak nudi zadnje tri greške.
- **Bolje ideje:**
  - (preporuka) Razgovor završava samostalnim zadatkom. Bez te provjere učenik lako zamijeni dobro objašnjenje za vlastito znanje.
  - „Nađi grešku u mom postupku”: učenik upiše korake, a AI pokaže prvi pogrešan. To štedi vrijeme i razvija kontrolu na ispitu.
  - Obrnuta uloga: učenik objašnjava pojam, a AI pita što nedostaje. Dobro za usmeno znanje i esejska pitanja.
  - Kartica iz razgovora: jedna rečenica, izvor i pitanje za ponavljanje za tri dana. Razgovor tada nastavlja raditi i nakon zatvaranja.
- **Po planu:** Gost i besplatan račun vide jedan unaprijed pripremljen primjer. Standard ima gotova provjerena objašnjenja bez razgovora. Pro ima razgovor, 150 poruka mjesečno i povijest.
- **Treba prije toga:** ai-profesor#12 i njegova baza, pouzdan zapis predanog ispita, uvoz i provjera izvora, nova tablica razgovora s brisanjem. Priprema odgovora i probni razgovori troše AI i traže odobrenje.
- **Gotovo je kad:** (1) povijest ostaje nakon osvježavanja i na drugom uređaju; (2) svaki navedeni izvor postoji i podupire tvrdnju; (3) nijedan nepredani zadatak nije objašnjen; (4) skup provjerenih pitanja po predmetu prolazi prije uključivanja.
- **Veličina i prioritet:** L; jezgra prije naplate Pro plana. Kartice i obrnuta uloga kasnije.

### 9. Mjerenje i prikaz AI potrošnje
- **Danas:** Svaki poziv prvo rezervira, a zatim bilježi trošak. Mjesečna granica od 150 broji samo razgovor, a ne i ocjenu eseja i objašnjenje uz pitanje. Učenik uz poruke vidi i iznos u eurima, koji mu ne pomaže.
- **Cilj za učenika:** Znati koliko pomoći mu je ostalo i sačuvati je za važne dane.
- **Kako treba raditi:**
  1. Svaka AI radnja prije pokretanja kaže koliko poruka troši.
  2. Razgovor, ocjena eseja i AI objašnjenje ulaze u istih 150.
  3. Učenik vidi preostalo i datum obnove, bez eura.
  4. Neuspjeli poziv ne troši poruku. Prekid veze ne naplaćuje isti zahtjev dvaput.
  5. Stanje se računa na poslužitelju, pa je isto na svim uređajima.
  6. Na nuli ostaju spremljeni razgovori i gotova objašnjenja, uz jasan nastavak bez AI-ja.
  7. Administrator vidi trošak po funkciji i upozorenje prije mjesečne granice.
- **Bolje ideje:**
  - (preporuka) Provjereno gotovo objašnjenje ne troši poruku. Učenik dobiva brži odgovor, a trošak pada što se više ponavljaju ista pitanja.
  - Učenik sam odvoji poruke, primjerice 30 za tjedan ispita. Tako ne ostane bez pomoći kad mu najviše treba.
  - Mjesečni osvrt „što ti je pomoglo”: razgovori nakon kojih je sličan zadatak riješen točno. Broji korist, a ne količinu razgovora.
- **Po planu:** Gost, besplatan račun i Standard nemaju AI brojač. Pro ima 150 poruka i najviše 3 € troška mjesečno po učeniku.
- **Treba prije toga:** Dovršeno brojenje svih triju radnji i odluka o obiteljskom planu. Ako trošak dosegne granicu prije 150 poruka, poruka mora to otvoreno reći.
- **Gotovo je kad:** (1) sve tri radnje umanjuju isti brojač; (2) dva istodobna zahtjeva ne prelaze granicu; (3) neuspjeh vraća rezervaciju; (4) zbroj zapisa odgovara prikazu.
- **Veličina i prioritet:** M; prije naplate Pro plana. Osvrt kasnije.

### 10. E-poruke sustava
- **Danas:** Postoje poruke za račun, obiteljski poziv, tjedni podsjetnik i obavijesti o upisima s potvrdom i odjavom. Nema poruke o neuspjeloj naplati, ispravku ključa ni izvještaja roditelju, a prijava na novosti ne sprema adresu. Tekstualna inačica podsjetnika još navodi maturu 2026.
- **Cilj za učenika:** Dobiti malo poruka, a svaku s razlogom.
- **Kako treba raditi:**
  1. Tri skupine: nužne za račun i naplatu, službeni rokovi te učenje.
  2. Učenje i rokovi uključuju se zasebno. Nužne poruke ostaju uvijek.
  3. Najviše jedna poruka o učenju tjedno, na dan koji učenik odabere, s jednim zadatkom.
  4. Bez aktivnosti nema prijekora. Poruka nudi najkraći povratak, a nakon tri neotvorena tjedna prestaje.
  5. Poveznica otvara točan zadatak i na drugom uređaju. Odjava radi bez prijave.
  6. Poruka koju je sustav poslao ne šalje se drugi put. Neuspjelo slanje se ponavlja i vidi u administraciji. Bez podataka se ne šalje izmišljen napredak.
- **Bolje ideje:**
  - (preporuka) Tjedna poruka s jednim pitanjem iz teme u kojoj je učenik griješio. Odgovor se otvara u aplikaciji, pa je poruka početak učenja, a ne reklama za povratak.
  - Obavijest o ispravku ključa: staro i novo stanje bodova, razlog i izvor. Pogreška tako postaje dokaz poštenja.
  - Večer prije ispita: vrijeme, dopušteni pribor i dolazak iz službenog izvora, bez novog gradiva. Smanjuje pogreške i tjeskobu.
- **Po planu:** Gost dobiva samo obavijesti koje je potvrdio. Svi računi dobivaju nužne poruke i, uz pristanak, rokove te tjednu poruku. Roditeljski izvještaj ide uz Pro.
- **Treba prije toga:** Jedan zapis postavki obavijesti, zapis grešaka po temama i spremljena povijest slanja. Veća količina pošte može imati novi mjesečni trošak.
- **Gotovo je kad:** (1) ista poruka ne stiže dvaput; (2) odjava vrijedi odmah i samo za odabranu skupinu; (3) svaki datum ima službeni izvor; (4) prijava na novosti ili stvarno radi ili je uklonjena.
- **Veličina i prioritet:** M; nužne poruke i ispravak ključa prije lansiranja, učenje uz lansiranje. **Zasebne novosti treba izostaviti** i ostaviti obavijesti o rokovima.

### 11. Administracija: pragovi, sadržaj i prijave pogrešaka
- **Danas:** Postoje pregled računa, uredničke odluke, kalendar, naplata i zapis promjena. Pragovi imaju uvoz s usporedbom i zaseban uređivač čije izmjene ostaju u pregledniku do izvoza. Otvoreni PR dodaje popis prijava i kvarova.
- **Cilj za učenika:** Učiti iz točnog sadržaja i znati da njegova prijava nije nestala.
- **Kako treba raditi:**
  1. Jedan red poslova spaja prijave istog zadatka i na vrh stavlja ono što mijenja bodove najviše učenika.
  2. Prijava odmah otvara zadatak, službeni odgovor i izvor.
  3. Ispravak ključa prije objave pokazuje koliko će se rezultata promijeniti i u kojem smjeru.
  4. Nakon potvrde bodovi se ponovno računaju, a učenici dobivaju obavijest. Prethodno stanje ostaje zapisano.
  5. Prag ima godinu, rok, službeni izvor, datum provjere i povijest. Praznina u izvoru ne briše postojeći prag.
  6. Prazan red kaže kada je zadnji put provjeren. Prekid veze čuva nacrt, a na drugom uređaju se nastavlja iz baze. Dvije istodobne izmjene ne prepisuju jedna drugu.
- **Bolje ideje:**
  - (preporuka) Red prema učinku: broj pogođenih učenika puta mogući bodovi. Mali tim prvo rješava ono što najviše šteti.
  - Upozorenje iz odgovora: ako najbolji učenici biraju isti „pogrešan” odgovor, zadatak ide na provjeru i bez prijave. Traži dovoljno pokušaja i ne mijenja ključ samo.
  - Učenik uz prijavu dobiva kratak ishod: ispravljeno, točno je kako jest ili čeka se izvor. Prijavljeni učenik to vidi na računu uz privolu za povezivanje, a gost prati prijavu oznakom.
  - Javna stranica ispravaka po ispitu. Pokazuje da se pogreške rješavaju i štedi ponovljene prijave.
- **Po planu:** Prijava pogreške dostupna je gostu i svakom računu. Plan ne određuje prednost ispravka. Administracija je samo za ovlaštene.
- **Treba prije toga:** administracija#7 i server#30, zapis pokušaja s verzijom ključa. Ishod prijave traži izmjenu baze, jer prijave danas ne sadrže podatke o učeniku.
- **Gotovo je kad:** (1) učinak ispravka vidi se prije objave; (2) ponovni izračun daje isti ishod i kad se pokrene dvaput; (3) nijedan prag nije objavljen bez izvora; (4) zapisano je tko je što promijenio i zašto.
- **Veličina i prioritet:** L; prijave i ispravak ključa prije lansiranja, upozorenje iz odgovora kasnije. **Dva alata za pragove treba spojiti u jedan** koji sprema u bazu.

## Ideje koje povezuju više funkcija

1. **Greška postaje sljedeći korak.** Pogrešan odgovor iz ispita vodi na objašnjenje, kratku vježbu, AI razgovor i pitanje u tjednoj poruci. Svaki predmet sam bira vježbu, a zajednički je samo zapis greške.
2. **Jedan ulaz natrag.** Prijava, uplata, e-poruka i drugi uređaj vraćaju učenika na isto mjesto rada. Svi koriste isti zapis „gdje si stao”.
3. **Učenik prvi vidi.** Izvještaj roditelju, promjena bodova i kraj pristupa prvo se pokazuju učeniku, jasno i prije učinka na druge.
4. **Provjereno jednom, korisno svima.** Provjereno objašnjenje koristi Standard, AI razgovor i tjedna poruka. Prijava pogreške povlači ga odjednom sa svih mjesta.

## Odluke

Vlasnik je 26. 12. 2026. prihvatio sve preporuke u nastavku. Izrada počinje nakon ispita i skripti.

1. **Koliko AI-ja ima obiteljski Pro?** Danas najbolji plan jednog člana vrijedi za sve, do četiri učenika, a trošak može narasti na 12 € mjesečno uz uplatu od 9,99 €. Preporuka: jedan Pro daje AI jednom odabranom učeniku; ostala djeca zadržavaju svoje planove.
2. **Što se događa kad naplata ne uspije?** Preporuka: pristup ostaje sedam dana, uz poruku prvi i peti dan. Nakon toga račun postaje besplatan, a sav rad ostaje.
3. **Smije li učenik učiti prije potvrde e-pošte?** Preporuka: da, u opsegu gosta i uz spremanje prvog poglavlja. Potvrda je uvjet za službeni ispit, kupnju i povezivanje roditelja.
4. **Ukidaju li se uvodni ekran i druga stranica planova?** Preporuka: da. Jedno ispitno pitanje na naslovnici zamjenjuje uvod, a jedna stranica planova obje sadašnje. Ogledno pitanje pritom gostu pokazuje je li odgovorio točno, što je mala iznimka od pravila da gost vidi samo ocjenu i bodove.
