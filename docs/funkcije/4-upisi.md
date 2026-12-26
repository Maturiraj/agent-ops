# Upisi: kalkulator, prijemni, medicinar i termini

Stanje: **odobreno** 26. 12. 2026. Kod je pročitan na glavnim granama, a otvoreni PR-ovi uzeti su u obzir.

**Glavna misao.** Učenik ne treba četiri alata, nego jedan odgovor: „Što želim upisati, koliko mi nedostaje i što da radim ovaj tjedan?” Danas isti učenik bodove upisuje na dva mjesta, cilj bira na tri, a kalkulator i prijemni isti rezultat mogu nazvati drukčije. Zato je prvi posao jedan popis studija, jedan izračun i jedan zapis cilja. Ostalo se gradi na tome.

**Brojke iz koda:** popis ima 333 studija s pragom iz 2025., a potvrđenu formulu ima 27. Za ostalih 306 učenik ne dobiva ni bodove ni procjenu. To je najveća rupa ovog područja.

**Važni datumi:** prijava mature traje do 15. 2. 2027. (NCVVO). Prijave studija traju od 1. 2. do 16. 7. 2027. u 13:59, a neki fakulteti imaju raniji rok (studij.hr). Funkcije koje pomažu odabrati predmete i razinu vrijede najviše prije 15. veljače.

### 1. Izračun bodova
- **Danas:** kalkulator računa po službenoj formuli odabranog studija i kaže što nedostaje. Polja su unaprijed popunjena (prosjek 4,0, hrvatski 60 %), pa učenik može vidjeti bodove koje nije unio. Prijemni imaju drugi obrazac i drugi izračun, a potvrđena je samo Medicina u Zagrebu.
- **Cilj za učenika:** jednom upišem ocjene i svugdje vidim iste bodove kojima vjerujem.
- **Kako treba raditi:**
  1. Učenik bira studij, a obrazac traži samo ono što taj studij boduje. Za FER ne traži esej ni postotak iz povijesti.
  2. Polja su prazna. Dok nešto nedostaje, piše „zasad X, nedostaje fizika”, bez usporedbe s pragom.
  3. Uz svaki predmet stoji koliko nosi bodova i odakle je brojka: „upisao si” ili „iz tvog ispita 2024.”.
  4. Unos se sprema sam. Gostu ostaje u pregledniku i prelazi na račun pri registraciji, uz pitanje ako na računu već nešto postoji.
  5. Bez veze izračun i dalje radi s formulom koja je već učitana. Izmjena se šalje kad se veza vrati, a na drugom uređaju vrijedi novija.
- **Bolje ideje:**
  - **Tri brojke umjesto jedne (preporuka).** U prosincu nitko ne zna svoj postotak. Uz predmet se mogu upisati „slab dan” i „dobar dan”, a rezultat je raspon, npr. 640 do 710. Učenik odmah vidi je li cilj dostižan i na dobar dan.
  - **Popuni iz mojih ispita.** Službene prve predaje daju postotak umjesto pogađanja. Uz njega piše rok i datum. Učenik ga smije promijeniti.
  - **Zašto baš toliko.** Svaki redak pokazuje račun riječima: „72 % × 360 bodova = 259,2”. Učenik nauči da svaki fakultet drukčije vrednuje isti predmet.
  - **„Računajte i moj studij”.** Uz studij bez formule stoji gumb za zahtjev. Broj zahtjeva određuje koja se formula sljedeća potvrđuje iz natječaja, pa se 306 studija ne rješava nasumce.
- **Po planu:** gost samo bodovi; besplatan račun i prag za jedan studij; Standard svi studiji; Pro isto. Raspon i račun riječima vide svi, jer su dio poštenog prikaza bodova.
- **Treba prije toga:** jedan popis studija za kalkulator i prijemne (danas je ručno povezano 10 studija), kalkulator#6 i prijemni#11, a za ispite zajednički zapis napretka.
- **Gotovo je kad:**
  - isti unos daje iste bodove u kalkulatoru, prijemnima i usporedbi
  - prazan obrazac ne pokazuje nijedan izmišljen broj
  - svaka formula ima poveznicu na natječaj, godinu i dvije neovisne provjere
  - unos s mobitela vidi se na računalu bez ručnog koraka
- **Veličina i prioritet:** L, prije lansiranja. Raspon M, uz lansiranje. Formule se dodaju stalno, po potražnji.

### 2. Pragovi i njihova godina
- **Danas:** jedan stupac iz AZVO tablice od 22. 9. 2025. Godina uglavnom piše. Trend je u prijemnima predviđen, ali prijašnjih potvrđenih godina nema, pa se ne prikazuje.
- **Cilj za učenika:** znam da je prag prošlost, a ne obećanje, i znam koliko se mijenja.
- **Kako treba raditi:**
  1. Uz svaki prag stoji godina, rok i izvor: „485,7 · ljeto ili jesen 2025. · AZVO”.
  2. Nova godina uvozi se u pripremu, uspoređuje s prethodnom i objavljuje tek nakon ljudske provjere.
  3. Kad se prag promijeni, učeniku kojem je to cilj stiže jedna obavijest sa starom i novom brojkom.
  4. Studij bez praga kaže zašto: nije objavljen, studij je nov ili se promijenio naziv.
  5. Bez veze ostaje zadnji učitani prag s datumom dohvaćanja.
- **Bolje ideje:**
  - **Koliko prag skače (preporuka).** Kad budu potvrđene barem tri godine, uz prag piše najmanji i najveći: „u tri godine od 455 do 512”. To je korisnije od strelice gore ili dolje, jer pokazuje kolika rezerva ima smisla.
  - **Je li studij bio popunjen.** Ako je upisanih bilo manje od mjesta, nizak prag znači da su primljeni svi koji su ispunili uvjete. To mijenja odluku, a baza već ima mjesto za prijavljene i upisane.
  - **Oznaka promijenjene formule.** Ako je fakultet promijenio bodovanje, stari prag nije usporediv i to jasno piše. Bez toga je i točan podatak zavaravajući.
- **Po planu:** gost ne vidi prag; besplatan račun jedan studij; Standard i Pro svi. Godina, izvor i upozorenje nikad se ne zaključavaju.
- **Treba prije toga:** kalkulator#6 i #7, prijemni#11, naredba za uvoz pragova iz modula server. Provjeriti je li AZVO objavio pragove za 2026.; kratka pretraga ih nije našla.
- **Gotovo je kad:**
  - nijedan prag se ne prikazuje bez godine
  - uvoz nove godine ne briše staru
  - razlika između službene tablice i aplikacije je nula, provjereno skriptom
- **Veličina i prioritet:** M, prije lansiranja za 2025. i 2026.; raspon kroz godine uz lansiranje ako se izvori potvrde.

### 3. Šansa za upis kao poštena procjena
- **Danas:** kalkulator kaže „Dobra šansa” od 30 bodova iznad praga, a prijemni „Siguran upis” već od 20. Granice su iste za svaki studij i nemaju izmjeren temelj.
- **Cilj za učenika:** razumijem koliko je cilj riskantan, bez lažne sigurnosti i bez obeshrabrenja.
- **Kako treba raditi:**
  1. Prvo se provjere uvjeti: razina, obvezni predmet, najmanji bodovi na prijemnom. Neispunjen uvjet piše prije svih brojki.
  2. Zatim stoji činjenica: „22 boda iznad praga iz 2025.”.
  3. Procjena dolazi tek nakon toga, s riječju „procjena” i razlogom u jednoj rečenici.
  4. Ako nema formule, praga ili cijelog unosa, piše što nedostaje i nema procjene.
  5. Procjena se ponovno računa kad se promijeni prag ili unos.
- **Bolje ideje:**
  - **Provjerena procjena (preporuka).** Pravilo se ispita na prošlim godinama: koliko je studija prag podiglo za više od 30 bodova? Tada poruka može glasiti: „Uz ovoliku rezervu prošlogodišnji bi prag bio dovoljan i godinu poslije kod 9 od 10 studija” (brojka je primjer, prava se mora izračunati). Nitko ne dobiva postotak iz zraka.
  - **Tri mirna naziva.** „S rezervom”, „oko praga” i „ispod praga” zamjenjuju „siguran” i „nemaš šanse”. Učenik ispod praga u prosincu ima šest mjeseci i poruka mu mora ostaviti sljedeći korak.
  - **Što bi promijenilo procjenu.** Uz oznaku stoji najmanja promjena: „14 bodova do sljedeće skupine, najlakše preko matematike”. Tako procjena vodi u rad, a ne u brigu.
- **Po planu:** gost ne vidi; besplatan račun za jedan studij; Standard i Pro za sve. AI ne daje procjenu, nego je samo objašnjava.
- **Treba prije toga:** jedan izračun (1) i pragovi za barem dvije uzastopne godine (2). Do tada samo razlika i oznaka „oko praga”.
- **Gotovo je kad:**
  - riječ „siguran” ne postoji ni na jednom ekranu
  - oba modula daju istu procjenu za isti unos
  - uz pravilo je objavljeno na koliko je studija i godina provjereno
- **Veličina i prioritet:** S za usklađivanje riječi i granica, prije lansiranja. M za provjeru na prošlim godinama, uz lansiranje.

### 4. Pretraga i odabir studija
- **Danas:** kalkulator traži po nazivu, fakultetu i gradu, ali „racunarstvo” bez kvačice ne nalazi „Računarstvo”. Prijemni to rade dobro, ali imaju svoj, manji popis. Anketa interesa šalje odgovore AI-ju, koji smije vratiti i studij kojeg nema na popisu.
- **Cilj za učenika:** s 333 mogućnosti dođem do pet koje me stvarno zanimaju.
- **Kako treba raditi:**
  1. Jedno polje traži naziv, kraticu, grad i uobičajene riječi („medicinska sestra” nalazi sestrinstvo), sa i bez kvačica.
  2. Filtri koji mijenjaju odluku: grad, područje, stručni ili sveučilišni, ima li prijemni i mogu li ga upisati sa svojim predmetima.
  3. Svaki rezultat pokazuje što traži od mature, a ne samo prag.
  4. Bez rezultata: najbliži naziv i gumb za uklanjanje zadnjeg filtra.
  5. Odabir ide u isti popis želja iz funkcije 7. Bez veze pretraga radi nad zadnjim učitanim popisom.
- **Bolje ideje:**
  - **„Koja vrata zatvaram?” (preporuka).** Učenik označi predmete i razine koje namjerava prijaviti, a aplikacija pokaže koliko mu studija ostaje otvoreno i što bi otvorila jedna promjena: „viša matematika otvara još N studija”. To je najvrjednije do 15. veljače, dok se prijava još može promijeniti.
  - **Studij s istim ulazom.** Uz svaki studij stoje drugi koji traže iste predmete. Učenik dobiva rezervni plan bez dodatnog učenja.
  - **Tri pitanja umjesto AI ankete.** Predmeti koje volim, grad i spremnost na prijemni daju popis iz stvarnih podataka. Isti odgovor uvijek daje isti popis, bez troška i bez izmišljenog studija.
- **Po planu:** pretraga, uvjeti i „koja vrata” dostupni su svima, bez praga. Besplatan račun ima prag za odabrani studij. Standard i Pro sortiraju po razlici do praga. AI anketa se ukida.
- **Treba prije toga:** zajednički popis studija i provjereni uvjeti (razina i obvezni predmeti) barem za najtraženije studije. Uvjeti su lakši za unos od cijele formule, pa mogu prvi.
- **Gotovo je kad:**
  - pretraga daje isti rezultat sa i bez kvačica u oba modula
  - svaki prikazani uvjet ima službeni izvor i godinu
  - broj otvorenih studija računa se samo iz studija s potvrđenim uvjetima i to piše
- **Veličina i prioritet:** S za pretragu, prije lansiranja. L za uvjete i „koja vrata”, prije 15. veljače ako vlasnik da prednost; inače gubi pola vrijednosti ove sezone.

### 5. „Što ako”: koliko mi još treba i u kojem predmetu
- **Danas:** kalkulator u Pro planu ima klizače: učenik nagađa promjenu i gleda zbroj. U prijemnima stoje tri savjeta s fiksnim povećanjem od 15 postotnih bodova. Ni jedno ne odgovara na pitanje „koliko mi točno treba”.
- **Cilj za učenika:** znam na čemu se jedan sat učenja najviše isplati za moj studij.
- **Kako treba raditi:**
  1. Učenik otvori cilj i odmah vidi: „Nedostaje 34 boda do praga iz 2025.”.
  2. Ispod su putovi koji sami zatvaraju razliku: „samo matematika: s 50 na 60 %” ili „matematika +5 i fizika +7”.
  3. Put koji traži više od 100 % ili popravak zaključanih ocjena se ne nudi.
  4. Učenik može zaključati predmet („hrvatski je to što je”) i traži se drugi put.
  5. Odabrani put postaje cilj po predmetima i ide u plan učenja. Pamti se na računu.
  6. Kad je već iznad praga, prikazuje se koliko smije izgubiti po predmetu. Bez cilja vodi na odabir studija.
- **Bolje ideje:**
  - **Cijena jednog postotka (preporuka).** Za svaki predmet piše koliko bodova za taj studij nosi 1 %. Na FER-u matematika nosi 3,6, fizika 2,4, a hrvatski 0 (hrvatski i dalje treba položiti). Učenik koji uči ono što ne boduje njegov fakultet to napokon vidi.
  - **Bodovi pretvoreni u zadatke.** „Još 10 % iz matematike” postaje, na primjer, „oko 6 bodova više u ispitu”, prema najvećem broju bodova službenog ispita. Uz temu u kojoj ih je izgubio, to je konkretan zadatak za večeras.
  - **Viša ili osnovna, u brojkama.** Gdje razina nije propisana, 80 % na osnovnoj vrijedi kao 50 % na višoj. Aplikacija kaže od kojeg postotka se viša isplati i upozori ako studij osnovnu uopće ne prihvaća. Ta odluka ima rok 15. veljače.
  - **Najlakši put, a ne najkraći.** Prednost imaju predmeti u kojima je zadnji službeni rezultat nizak, a prostor za rast velik. Oznaka: procjena.
- **Po planu:** gost ne vidi; besplatan račun za svoj jedan studij dobiva razliku i cijenu postotka; Standard putove za sve studije; Pro vezu s napretkom kroz vrijeme i spremljene varijante.
- **Treba prije toga:** jedan izračun (1), cilj na računu (7). Zadaci i teme traže podatke o ispitima i napredak.
- **Gotovo je kad:**
  - svaki ponuđeni put, unesen u kalkulator, stvarno dosegne prag
  - nijedan put ne prelazi 100 % i ne krši uvjet razine
  - odabrani put vidi se u planu učenja i na drugom uređaju
- **Veličina i prioritet:** M, uz lansiranje. Cijena postotka je S i smije prije lansiranja. Veza na zadatke kasnije.

### 6. Usporedba studija
- **Danas:** dvije odvojene usporedbe. Kalkulator svima dopušta tri i pokazuje četiri brojke. Prijemni imaju 2 ili 4 i dvadesetak redaka, među njima „popularnost” bez službenog izvora i AI uvid. Popis za usporedbu drže u pregledniku, svaki za sebe.
- **Cilj za učenika:** između dva ili tri studija mogu odlučiti, a ne samo gledati tablicu.
- **Kako treba raditi:**
  1. Učenik bira iz popisa želja; jedna usporedba vrijedi u cijeloj aplikaciji.
  2. Prvo se prikazuju samo razlike, a ono što je isto stoji skupljeno na kraju.
  3. Redci: što se traži, moji bodovi, prag i godina, rokovi, prijemni, trajanje, grad i službena stranica.
  4. Prazan podatak piše „nije objavljeno”, bez zamjenske brojke.
  5. Bez veze vidi se zadnja učitana usporedba s datumom. Spremljene usporedbe (Pro) otvaraju se na svakom uređaju.
- **Bolje ideje:**
  - **Zajednički posao i dodatni posao (preporuka).** Usporedba pokaže što učenje za jedan studij već pokriva za drugi: „isti su hrvatski, matematika i engleski, za drugi treba još kemija”. Tako rezervni izbor prestaje biti dvostruki rad.
  - **Rečenica zaključka iz podataka.** „Bliže si A za 40 bodova, ali B nema prijemni.” Sastavlja se iz pravila, pa je besplatna, točna i jednaka svaki put.
  - **Usporedi za roditelja.** Jedna stranica za ispis ili dijeljenje, bez osobnih postotaka dok ih učenik ne uključi. Razgovor doma često je dio odluke.
- **Po planu:** gost i besplatan račun ne, uz jasan primjer; Standard do 2; Pro do 4, spremanje i AI pitanje o usporedbi (broji se u 150 poruka).
- **Treba prije toga:** kalkulator#6 (granice po planu), prijemni#11 i #12, server#15, jedan popis studija. Redak „popularnost” ukloniti dok nema službenog izvora.
- **Gotovo je kad:**
  - postoji samo jedna usporedba i jedna granica po planu
  - svaka brojka ima izvor ili piše „nije objavljeno”
  - prelazak s Pro na Standard ne briše spremljeno, nego otvara prva dva
- **Veličina i prioritet:** M, uz lansiranje. Granice 2 i 4 su S, prije lansiranja.

### 7. Spremanje ciljeva i popis prioriteta
- **Danas:** kalkulator ima favorite i cilj u pregledniku, prijemni ciljeve na računu, a besplatni studij se bira zasebno. Učenik koji promijeni mobitel gubi favorite. Redoslijed ciljeva postoji u bazi, ali ga učenik ne može mijenjati.
- **Cilj za učenika:** imam svoj popis želja koji mogu gotovo prepisati u službenu prijavu.
- **Kako treba raditi:**
  1. Jedan gumb „Želim” na svakom studiju. Prvi postaje glavni cilj i vidi se na ploči i u planu.
  2. Učenik slaže redoslijed povlačenjem ili tipkama gore i dolje.
  3. Uz svaki studij stoji sljedeći rok i ono što nedostaje.
  4. Prije 1. veljače piše „priprema”, nakon toga poveznica na službenu prijavu. Uvijek jasno piše da ovo nije prijava na studij.
  5. Bez veze promjena čeka i šalje se poslije. Ako su dva uređaja mijenjala redoslijed, učenik bira koji vrijedi.
  6. Prazan popis nudi pretragu i pitanje „koja vrata zatvaram”.
- **Bolje ideje:**
  - **Slaži po želji, ne po strahu (preporuka).** Sustav svakoga upisuje na najviši izbor na kojem ostvari pravo, pa visok riskantan izbor ne kvari niže. Aplikacija to pokaže na učenikovu popisu: „Ako prvi ne prođe, gleda se drugi.” Uklanja čestu i skupu zabludu. Pravilo i najveći broj izbora prvo potvrditi u uvjetima za 2027.
  - **Provjera popisa.** Upozorava samo na stvarno: svi izbori ispod praga, nema nijednog bez prijemnog, dva prijemna isti dan ili predmet koji nije prijavljen.
  - **Popis za dan rang-lista.** Dana 7. 7. i 16. 7. 2027. aplikacija otvara kratki podsjetnik: rok u 13:59, što se još smije mijenjati i gdje. Tog dana učenik nema živaca tražiti pravila.
- **Po planu:** gost popis u pregledniku, bez praga; besplatan račun jedan cilj na računu; Standard cijeli popis s redoslijedom; Pro spremljene usporedbe i varijante popisa.
- **Treba prije toga:** jedinstvena oznaka studija u oba modula, prijenos favorita iz preglednika na račun, postojeća tablica ciljeva proširena na studije izvan prijemnih.
- **Gotovo je kad:**
  - glavni cilj je isti u kalkulatoru, prijemnima, planu i na ploči
  - favorit s mobitela vidi se na računalu
  - brisanje računa briše i ciljeve
  - besplatni izbor jednog studija učenik potvrđuje jednom, svjesno, i vrijedi svugdje
- **Veličina i prioritet:** M, prije lansiranja (o njoj ovise plan, ploča i „što ako”). Provjera popisa uz lansiranje, najkasnije do 1. veljače.

### 8. Priprema za prijemne ispite
- **Danas:** stranica studija ima gradivo, rokove i kalkulator. Zadataka nema, a tekst obećava „arhivu svih zadataka s prethodnih prijemnih i rješenja” i vodi na cjenik. Rokovi za 2027. ispravno pišu da nisu potvrđeni.
- **Cilj za učenika:** znam što prijemni traži i kako se spremiti uz maturu, a ne nakon nje.
- **Kako treba raditi:**
  1. Učenik otvori prijemni i vidi službeni opis: dijelovi, trajanje, bodovi, najmanji rezultat, izvor i godina.
  2. Popis tema dijeli se na „već pokriva matura” i „samo za prijemni”.
  3. Kratka početna provjera po predmetu daje polaznu točku.
  4. Tjedni rad: teme iz obaju popisa, zadaci, ponavljanje pogrešaka.
  5. Zadnjih tjedana puna proba u stvarnom trajanju. Prekid veze ne gubi odgovore, a proba se nastavlja na drugom uređaju s preostalim vremenom.
  6. Za prijemni bez zadataka ostaju opis, rokovi i službena stranica. Ne nudi se naplata za nešto čega nema.
- **Bolje ideje:**
  - **Dvostruka korist (preporuka).** Uz svaku temu piše služi li maturi, prijemnom ili oboma. Za Medicinu učenik vidi da ga biologija, kemija i fizika vode u oba ispita i počinje od preklapanja. Veći dio gradiva i zadataka već postoji ili se izrađuje za maturu, pa se ne plaća dvaput.
  - **Prvo spasi najslabiji predmet.** U Medicini Zagreb nije dovoljan zbroj, nego i najmanje 80 od 200 bodova iz svakog predmeta te 305 od 600 ukupno. Zato se raspored računa prema predmetu koji je najbliže ispadanju, ne prema prosjeku.
  - **Prozor nakon mature.** Od zadnjeg ispita mature do prijemnog ostaje malo dana. Čim datum bude objavljen, aplikacija pokaže koliko ih je i što se mora završiti prije lipnja.
  - **Provjere koje nisu test.** Za motoriku ili likovnu provjeru daje se službeni popis zahtjeva i što donijeti, bez lažnog „simulatora”.
- **Po planu:** svi vide opis, uvjete, rokove i podjelu tema; Standard popis gradiva i veze na skripte; Pro početnu provjeru, zadatke, probe i ponavljanje.
- **Treba prije toga:** službeni opis po fakultetu, prava na prošle zadatke ili autorski zadaci s neovisnom provjerom, teme povezane s katalogom mature. Obećanje o arhivi ukloniti odmah.
- **Gotovo je kad:**
  - nijedan tekst ne obećava zadatke koji ne postoje
  - proba poštuje službeni broj zadataka, trajanje i najmanje bodove po dijelu
  - svaki zadatak nosi oznaku „službeni” ili „autorski” i ima provjereno rješenje
- **Veličina i prioritet:** S za ispravak teksta i podjelu tema, prije lansiranja. L za Medicinu Zagreb kao jedini prvi prijemni, uz lansiranje ili do ožujka 2027. Ostali kasnije, po broju učenika koji ih ciljaju.

### 9. Medicinar i procjena spremnosti
- **Danas:** ekran s napretkom po predmetima, slabim temama, tjednim AI pregledom i ljestvicom. Otvara se za svaki studij s prijemnih, ne samo za medicinu. Simulator ne postoji. Kartica spremnosti skrivena je iza postavke, a njezina formula ima 30 % za simulator i donju granicu 5.
- **Preporuka: spojiti s funkcijom 8.** Medicinar nije zaseban proizvod nego „Moj cilj” za učenika koji ide na prijemni. Ostaje isti sadržaj na jednom mjestu, bez drugog naziva i druge naplate.
- **Cilj za učenika:** znam što sam svladao, što nisam i što prvo popraviti.
- **Kako treba raditi:**
  1. Ekran se otvara iz glavnog cilja i pokazuje predmete tog prijemnog.
  2. Svaka tema ima jedno od četiri stanja: nije provjereno, slabo, u redu, potvrđeno ponovno nakon razmaka.
  3. Spremnost se izražava činjenicama: „provjereno 18 od 42 teme, 11 u redu”. Postotak se ne prikazuje dok nema probe.
  4. Nakon barem dvije pune probe prikazuje se raspon rezultata po predmetu i položaj prema najmanjim bodovima.
  5. Početno stanje nudi provjeru od deset minuta. Bez veze vidi se zadnje spremljeno stanje i njegov datum.
- **Bolje ideje:**
  - **Spremnost koja zna reći „ne znam” (preporuka).** Neprovjerena tema je najveći rizik pa je prva na popisu, a ne nula u prosjeku. Učenik prestaje ponavljati ono što već zna jer mu je ugodno.
  - **Znanje stari.** Tema potvrđena u siječnju traži kratku provjeru u svibnju. Dva pitanja vrijede više od ponovnog čitanja.
  - **Najslabija karika.** Uz ukupno stoji predmet koji je najbliži minimumu, jer on odlučuje o ulasku na rang-listu.
  - **Tjedni pregled bez AI-ja.** Tri rečenice iz pravila: što je napredovalo, što je stalo, što je sljedeće. AI se pokreće samo na zahtjev i broji se kao poruka. Trošak je predvidljiv.
- **Po planu:** besplatan račun vidi podjelu tema i svoja stanja bez rasporeda; Standard slabe teme; Pro provjere, probe, raspon i napredak kroz vrijeme. Roditelj vidi samo postotak vježbi.
- **Treba prije toga:** funkcija 8, zapis pokušaja po temi, medicinar#9 i #10. Ljestvicu izostaviti: bez simulatora je prazna, a s malo učenika ne govori ništa i podiže strah.
- **Gotovo je kad:**
  - nijedna brojka ne koristi mjeru koje nema
  - učenik bez podataka ne vidi postotak
  - dodavanje odgovora mijenja stanje samo te teme
  - stare poveznice na medicinar vode na novi ekran
- **Veličina i prioritet:** M, zajedno s prvim prijemnim. Do tada kartica spremnosti ostaje skrivena, a ljestvica se uklanja (S, prije lansiranja).

### 10. Termini i rokovi te dodavanje u kalendar
- **Danas:** 80 zapisa ispita za dva roka iz službenih PDF-ova, uz mogućnost objave ispravka. Popis je isti za sve. Rokovi upisa stoje posebno, dijelom upisani u kod kalkulatora. Dodavanja u kalendar nema.
- **Cilj za učenika:** vidim samo svoje datume i ne moram ih pamtiti.
- **Kako treba raditi:**
  1. Učenik otvori „Moji termini”. Predmeti dolaze iz već odabranih, a gost ih označi na mjestu.
  2. Vide se ispiti, prijava mature, rezultati, prigovori, prijava studija i rang-liste, jednim slijedom.
  3. Gumb „Dodaj u kalendar” nudi pretplatu na kalendar (sam se osvježava) ili datoteku (jednokratno).
  4. Svaki događaj ima sat početka i kraja, izvor i podsjetnik. Vremenska zona je hrvatska.
  5. Kad službeni datum bude ispravljen, pretplata se mijenja, a učenik na računu dobiva obavijest. Uz datoteku jasno piše da se ne osvježava.
  6. Bez odabranih predmeta stoji cijeli popis. Bez veze ostaje zadnji učitani raspored s datumom provjere, a kalendar u mobitelu radi i dalje.
- **Bolje ideje:**
  - **Kalendar koji se sam ispravlja, bez računa (preporuka).** Poveznica sadrži samo šifre predmeta i razine, bez imena i računa. Jedan dodir i cijela sezona je u mobitelu, a učenik se i bez otvaranja aplikacije sjeti kad prijava završava. Nema nove usluge ni troška. Brzina osvježavanja ovisi o kalendaru u mobitelu, pa se hitni ispravci šalju i obavijesti.
  - **Upozorenje na težak dan.** Kemija i Sociologija su 4. 6. isti dan, Biologija i Povijest 10. 6., a Etika i Vjeronauk 25. 6. počinju istodobno. Učenik to mora znati prije 15. veljače, dok bira predmete.
  - **Dva različita roka, jasno odvojena.** „Prijavi ispite mature do 15. 2.” i „prijavi studije od 1. 2. do 16. 7. u 13:59” učenici lako pomiješaju. Bez prijave ispita nema ni bodova za upis, pa prvi rok ima jače podsjetnike: 30, 7 i 2 dana prije.
  - **Razmak kao plan.** Između Hrvatskog (16. i 17. 6.) i Engleskog (18. 6.) nema dana za učenje, a do Matematike (24. 6.) ima ih pet. Plan učenja to čita iz kalendara i Engleski završava ranije.
- **Po planu:** cijeli kalendar, pretplata i upozorenja besplatni su svima, i gostu. Rok je osnovna informacija i najbolji razlog za povratak. Pro samo dobiva vezu s pripremom za prijemni.
- **Treba prije toga:** jedan službeni izvor i za rokove upisa (studij.hr), uz isti postupak ispravka kao za ispite; odabir predmeta (dashboard#5, plan-ucenja#9, checklist#6); prijemni#9 za obavijesti.
- **Gotovo je kad:**
  - datumi u aplikaciji i kalendaru jednaki su službenim dokumentima, provjereno skriptom
  - događaj se ispravno otvara na iPhoneu, Androidu i u Google kalendaru
  - ispravak mijenja postojeći događaj i ne stvara dvostruki
  - nijedan datum nije upisan izvan zajedničkog kalendara
- **Veličina i prioritet:** M, prije lansiranja. Pregled teških dana je S i mora prije 15. veljače.

## Ideje koje povezuju više funkcija
1. **„Moj cilj” kao jedna nit.** Studij, bodovi, razlika, odabrani put i sljedeći rok jedan su zapis na računu. Ploča, plan učenja, prijemni i roditeljski uvid samo ga čitaju.
2. **Odluka do 15. veljače.** Jedan kratki vodič spaja predmete, razinu, otvorena vrata i teške dane u kalendaru. Učenik na kraju ima popis za prijavu mature. Ovo je najjači razlog da netko otvori aplikaciju baš sada.
3. **Od ispita do upisa.** Nakon službene predaje učenik vidi: „Ovaj rezultat iz matematike znači +18 bodova za tvoj studij, do praga nedostaje još 16.” Ispit prestaje biti samo ocjena.
4. **Od praga do večeras.** Put iz „što ako” prelazi u temu, tema u skriptu i vježbu, a novi rezultat natrag u bodove. Krug se zatvara bez AI-ja.

## Redoslijed
| Kada | Što |
|---|---|
| odmah, mali poslovi | prazna polja, iste riječi za procjenu, tekst o arhivi, granice usporedbe, bez ljestvice |
| do 15. veljače | jedan popis studija i cilj, kalendar, viša ili osnovna, „koja vrata” za najtraženije studije |
| uz lansiranje | putovi do praga, provjerena procjena, usporedba s razlikama, prijemni za Medicinu Zagreb |
| kasnije | ostali prijemni, veza na pojedine zadatke, raspon pragova kroz više godina |

## Odluke

Vlasnik je 26. 12. 2026. prihvatio sve preporuke u nastavku. Izrada počinje nakon ispita i skripti.
1. **Kojim redom dolaze formule za 306 studija?** Preporuka: prvo 30 najtraženijih studija, zatim po broju zahtjeva učenika. Uvjeti (predmeti i razina) unose se prije cijele formule. To je najveći posao ovog područja, ali bez njega Standard „svi studiji” znači samo popis pragova.
2. **Medicinar kao zaseban dio ili dio prijemnih?** Preporuka: spojiti u „Moj cilj” i početi samo s Medicinom Zagreb. Ljestvicu i AI anketu izostaviti.
3. **Odakle zadaci za prijemni?** Preporuka: autorski zadaci prema službenom opisu, a prošli službeni samo uz pisano dopuštenje fakulteta. Izrada i stručna provjera su novi trošak rada. Dok ih nema, Pro ne smije reklamirati pripremu kao gotovu.
4. **Što znači „spremanje” u Pro planu?** Preporuka: jedan cilj na računu besplatno, popis s redoslijedom i putovi do praga u Standardu, a spremljene usporedbe, varijante i napredak kroz vrijeme u Pro planu. Danas je „što ako” zaključan za Pro.

## Izvori za datume i pravila
- Ispiti mature: službeni vremenici NCVVO-a za prvi i drugi rok 2026./2027., preko kalendara modula termini.
- Rokovi upisa: [studij.hr, kalendar](https://www.studij.hr/kalendar), pročitano 26. 12. 2026.
- Formule i najmanji bodovi: natječaji sveučilišta navedeni u kalkulatoru. Uvjete za upis 2027./2028. treba ponovno potvrditi kad budu objavljeni.
