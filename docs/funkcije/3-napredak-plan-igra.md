# Napredak, plan učenja, igra i obavijesti

Stanje: **odobreno** 26. 12. 2026. Temelji se na čitanju glavnih grana modula `dashboard`, `plan-ucenja`, `checklist`, `game` i `server` te opisa otvorenih PR-ova 26. 12. 2026. Izgleda ovdje nema. „Danas” opisuje glavnu granu, a PR-ovi koji nešto već rješavaju navedeni su pod „Treba prije toga”.

**Glavna misao:** učenik ne treba devet alata, nego jedan odgovor na pitanje „što da radim sada i isplati li se”. Zato svi dijelovi čitaju isti napredak, a svaki zadatak otvara točno ono što treba riješiti.

**Što izbaciti ili spojiti**

| Dio | Prijedlog | Razlog |
|---|---|---|
| Bodovi, razine i niz u kontrolnom popisu | izbaciti | nagrađuju kvačicu, a ne znanje |
| Ručni upis sati, raspoloženja i bilješki u planu | zamijeniti jednim gumbom „Učio sam izvan aplikacije” | ostalo se vidi iz rada; raspoloženje je osobni podatak bez svrhe |
| Primjeri brojki iza zamućenja | izbaciti | izgledaju kao podaci učenika |
| Plan koji sastavlja AI | izbaciti | ruta postoji, ali je nijedan ekran ne poziva; pravila rade isto bez troška |
| Kategorija „Priprema ispita” u kontrolnom popisu | preseliti u plan | isti posao stoji na dva mjesta |

---

## 1. Jedan napredak na računu

- **Danas:** pokušaji ispita su na računu. Čitanje ostaje samo u pregledniku; za višu matematiku postoji kod za spremanje, ali ga nijedno poglavlje ne koristi. Baza već može primiti vježbe iz skripti i igre, ali ih nijedan modul još ne upisuje. Igra ima svoj zasebni zapis znanja.
- **Cilj za učenika:** što god riješi i gdje god to riješi, broji se jednom i vidi se svugdje.
- **Kako treba raditi:**
  1. Bilježi se samo ono iz tablice ispod. Tekst odgovora i vrijeme gledanja ne ulaze u napredak.
  2. Svaki događaj ima vlastitu oznaku, pa ponovljeno slanje ne broji dvaput.
  3. Učenik odmah vidi rezultat radnje i jednu od tri poruke: „spremljeno”, „čeka vezu” ili „nije spremljeno, pokušaj ponovno”.
  4. Bez veze čitanje i autorske vježbe rade dalje. Događaji čekaju u pregledniku i šalju se sami pri povratku veze ili sljedećem otvaranju.
  5. Ispit i igra trebaju poslužitelj za bodove. Bez veze odgovori ostaju sačuvani, ali se ocjena ne prikazuje dok ne stigne.
  6. Na drugom uređaju „Nastavi” otvara isto mjesto: poglavlje i lekciju, započeti ispit ili rundu.
  7. Prazno stanje kaže „Još nema rezultata” i nudi jedan prvi korak. Nikad ne piše 0 %.

| Događaj | Kad nastaje | Odakle se čita |
|---|---|---|
| otvoreno | učenik otvori poglavlje; pamti se i zadnja lekcija | novi zapis poglavlja |
| završeno | prošao sve lekcije i riješio kratki kviz | novi zapis poglavlja |
| točno, netočno | svaki ocijenjeni zadatak u ispitu, vježbi, kvizu i igri | postojeći zapis pokušaja, ne kopira se |
| za ponavljanje | računa se iz netočnih ili učenik sam označi | samo ručna oznaka se sprema |

**Spajanje starog napretka iz preglednika**

| Podatak | Pravilo |
|---|---|
| Pročitana poglavlja | uzima se dalje mjesto, nikad se ne vraća unatrag |
| Stare pogreške i vježbe | prenose se jednom, s oznakom „iz preglednika”; ulaze u ponavljanje, ali ne u statistiku |
| Rezultat ispita gosta | ostaje vidljiv kao proba, nikad nije službeni |
| Kvačice iz kontrolnog popisa | unija računa i uređaja (danas se kvačice uređaja gube ako račun već ima neku) |
| Predmeti | izbor na računu ima prednost; ako ga nema, uzima se s uređaja |
| Stari bodovi i nizovi | ne prenose se |

Prije spajanja aplikacija pita: „Na ovom uređaju ima napredak bez računa: 4 poglavlja, 12 zadataka. Je li tvoj?” To je važno na školskom ili obiteljskom računalu.

- **Bolje ideje:**
  - **„Znam”, „učim” i „zaboravljam” umjesto postotka (preporuka).** Tema je „znam” tek nakon točnih odgovora u dva različita dana. Prelazi u „zaboravljam” ako mjesec dana nije ponovljena. Postotak pročitanog daje lažnu sigurnost, a ovo učeniku kaže što treba vratiti.
  - **„Kako znate?”** Uz svaku tvrdnju o temi otvara se popis zadataka iz kojih je nastala. Učenik vjeruje savjetu koji može provjeriti, a pogrešna tema se lakše prijavi.
  - **Ispravljeni ključ popravlja i napredak.** Kad se bodovi ponovno izračunaju, mijenja se i stanje teme, a zadatak nestaje iz ponavljanja. Učenik ne vježba tuđu pogrešku.
- **Po planu:** gost ima napredak samo u pregledniku. Besplatan račun sprema sve i vidi stanje poglavlja i zadnje rezultate. Standard vidi stanje po temama. Pro vidi i kretanje kroz vrijeme.
- **Treba prije toga:** nova tablica za poglavlja (zasebna izmjena baze); ispiti, skripte i igra moraju početi slati ishode po zadatku; dashboard#6. U modulu `game` već postoji red čekanja za slanje bez veze koji se nigdje ne koristi; preporuka je iskoristiti ga za sve. Stanje po temama traži polje `tema` u ispitnoj bazi.
- **Gotovo je kad:** isti događaj poslan triput broji se jednom; poglavlje započeto na mobitelu nastavlja se na računalu na istoj lekciji; prijava drugog učenika na istom uređaju ne preuzima tuđi napredak; ploča, plan i roditelji za isti dan pokazuju isti broj.
- **Veličina i prioritet:** L, prije lansiranja. Stanja „znam” i „zaboravljam” M, uz lansiranje.

## 2. Odabir predmeta i razina

- **Danas:** plan nudi 24 predmeta, a kontrolni popis 13. U planu se može odabrati samo jedan strani jezik. Razina se ondje bira samo za matematiku i engleski, a službeni kalendar je ima i za druge jezike. Rješenje postoji u tri povezana PR-a.
- **Cilj za učenika:** jednom kaže što polaže i u aplikaciji vidi samo to.
- **Kako treba raditi:**
  1. Nakon registracije jedno pitanje: „Što polažeš?”. Hrvatski je već označen.
  2. Za predmet s dvije razine bira A, B ili „još ne znam”.
  3. „Još ne znam” ne koči ništa: nudi oba ispita i podsjeća na odluku prije roka prijave.
  4. Može preskočiti. Tada vidi sve predmete i poziv da odabere.
  5. Promjena je moguća uvijek. Napredak uklonjenog predmeta ostaje spremljen i vraća se s njim.
  6. Bez veze se izbor čuva u pregledniku i šalje kasnije. Ako se razlikuje od računa, vrijedi noviji.
- **Bolje ideje:**
  - **Odluka o razini prije kraja prijave (preporuka).** Službeni kalendar navodi prijavu ljetnog roka do 15. veljače 2027. Prije toga aplikacija na jednom mjestu pokaže učenikov rezultat na ispitu A i B i koju razinu traži studij koji ga zanima. Pogrešna razina može zatvoriti studij, a poslije roka se to teško popravlja. Aplikacija ne odlučuje umjesto učenika.
  - **„Trebam za prolaz” ili „trebam za upis” uz svaki predmet.** To učenik zna bolje od ikakvog izračuna, a mijenja koliko vremena predmet zaslužuje.
  - **Izborni predmet na probu.** Učenik predmet označi kao „razmišljam”. Dobije jedan ispit i kratak uvid u opseg gradiva, a predmet još ne ulazi u plan ni u podsjetnike.
- **Po planu:** jednako za sve račune. Gost bira samo za tu posjetu. Usporedba razina s uvjetima svih studija ide uz Standard; besplatan račun je vidi za svoj jedan studij.
- **Treba prije toga:** checklist#6, plan-ucenja#9 i dashboard#5, spojeni zajedno. Za prvu ideju službeni uvjeti studija s razinom i termini provjereni sa službenim kalendarom. Trajno rješenje čuva izbor u profilu, a ne u postavkama kontrolnog popisa. Popis treba s 24 proširiti na svih 28 predmeta koji se lansiraju.
- **Gotovo je kad:** promjena na jednom mjestu vidi se na svim ekranima; uklonjeni i vraćeni predmet ima isti napredak; „još ne znam” nestaje iz podsjetnika nakon roka prijave.
- **Veličina i prioritet:** S za spajanje PR-ova, prije lansiranja. Odluka o razini M; mora biti gotova prije 15. veljače 2027., inače za ovu generaciju nema vrijednosti.

## 3. Učenička ploča i „Danas”

- **Danas:** „Danas” predlaže do tri zadatka s razlogom, prema rezultatu, planu i datumu ispita. To je dobar temelj. Ispod su kartice koje ponavljaju izbornik. „Nastavi skriptu” otvara predmet, a ne poglavlje. Kartica skripti pokazuje poglavlje s najvećim postotkom, a „Danas” zadnje otvoreno, pa se mogu razlikovati.
- **Cilj za učenika:** u deset sekundi zna što će raditi i zašto baš to.
- **Kako treba raditi:**
  1. Prvo je „Nastavi”, ako je nešto započeto.
  2. Zatim „Danas”: jedan glavni zadatak s razlogom i trajanjem, još najviše dva ispod njega.
  3. Učenik bira koliko vremena ima: 10, 25 ili 45 minuta. Zadatak se tome prilagodi.
  4. Dodir otvara točno taj zadatak ili lekciju. Po završetku se zadatak sam označi.
  5. „Ne danas” zamijeni zadatak drugim, bez pitanja i bez posljedice.
  6. Kad je dan gotov, piše „Za danas je dosta”. Dodatni rad je ponuda, ne obveza.
  7. Novi učenik dobije dva koraka: kratku provjeru iz jednog predmeta i odabir predmeta. Bez veze se prikazuje zadnji učitani „Danas” s oznakom vremena.
- **Bolje ideje:**
  - **„Gdje su ti bodovi” (preporuka).** Za svaku temu se spoji koliko bodova nosi u prošlim službenim ispitima i koliko ih učenik gubi. Umjesto „slaba si iz trigonometrije” piše: „Ova tema je u zadnjih pet ispita nosila prosječno 6 bodova, ti si dobio oko 2” (brojke su primjer). Učenik s malo vremena treba najveći dobitak, a to često nije najslabija tema. Označava se kao procjena.
  - **Zadatak od 5 minuta kad je teško početi.** Ponudi se tek nakon stanke od tri dana: tri pitanja iz teme koju učenik već zna. Prvi uspjeh spušta strah bolje od popisa zaostataka.
  - **Tjedan prije ispita ploča prelazi na jedan predmet.** Sakriju se ostali prijedlozi, osim ako je i drugi ispit u istih sedam dana. Novo gradivo se više ne predlaže, samo ponavljanje i jedan ispit na vrijeme.
- **Po planu:** gost nema ploču. Besplatan račun ima „Nastavi” i „Danas” po predmetu. Standard dobiva prijedloge po temi i „Gdje su ti bodovi”. Pro uz to vidi promjenu kroz vrijeme.
- **Treba prije toga:** funkcija 1; dashboard#5 i #6; tema i bodovi uz svaki zadatak u ispitnoj bazi; poveznica koja otvara pojedini zadatak (modul `ispiti`) i pojedino poglavlje (modul `skripte`).
- **Gotovo je kad:** svaki prijedlog vodi ravno na sadržaj, a ne na popis; svaki razlog se može provjeriti u podacima; isti učenik na dva uređaja vidi isti „Danas”; bez rezultata nema tvrdnji o slabosti.
- **Veličina i prioritet:** M, prije lansiranja (nastavak, trajanje, izravne poveznice). „Gdje su ti bodovi” M, uz lansiranje, po predmetima kako baza dobiva teme.

## 4. Izrada plana učenja

- **Danas:** plan je popis tjedana, svaki s jednim predmetom i temom iz ručno pisanog popisa. Tema nije povezana s poglavljem, pa učenik sam traži gradivo i sam označava tjedan. Plan mogu spremiti samo plaćeni računi. Spremanje novog plana prvo gasi stari.
- **Cilj za učenika:** pretvori „imam šest mjeseci i pet predmeta” u konkretan ovaj tjedan.
- **Kako treba raditi:**
  1. Predmeti i razine dolaze iz funkcije 2. Učenik unese samo dane i približno vrijeme, npr. tri dana po 45 minuta.
  2. Plan se slaže unatrag od datuma svakog ispita: zadnja dva tjedna za cijele ispite i ponavljanje, prije toga gradivo.
  3. Stavka plana je uvijek stvarna stvar: poglavlje, vježba ili ispit, s procjenom trajanja i izravnom poveznicom.
  4. Prije spremanja vidi: „Stane 31 od 38 tema. Za sve bi trebalo još 40 minuta tjedno.” Bira hoće li dodati vrijeme ili izostaviti ponuđene teme.
  5. Riješeno poglavlje samo se označava u planu, bez obzira odakle ga je otvorio.
  6. Prazno stanje nudi plan za ovaj tjedan iz već odabranih predmeta, jednim dodirom.
  7. Prekid pri spremanju ostavlja stari plan. Izmjena s dva uređaja zadržava sve odrađeno.
- **Bolje ideje:**
  - **Tjedan ima jedan prazan termin (preporuka).** Plan namjerno ostavlja oko petine vremena slobodno. Test u školi ili bolest tada ne ruše plan. Plan koji prvi put „padne” lako je napustiti.
  - **Provjera prije učenja.** Uz svaku temu učenik može prvo riješiti pet pitanja. Ako zna četiri ili pet, tema se preskače i vraća kasnije kao ponavljanje. Tako se vrijeme ne troši na ono što već zna.
  - **Prvi ispit na početku, ne na kraju.** Drugi tjedan plana sadrži cijeli ispit iz predmeta koji učenika najviše brine. Prva predaja je službena, pa se učeniku to jasno kaže prije početka i može odabrati samo vježbu.
  - **Dva predmeta naizmjence u tjednu.** Miješanje je teže, ali se gradivo bolje pamti nego kad se jedan predmet uči u bloku.
- **Po planu:** gost vidi primjer jednog tjedna bez spremanja. Besplatan račun: spremljen plan za tekući tjedan. Standard: cijeli plan do ispita i prilagodba. Pro: isto, uz praćenje kroz vrijeme. AI se u planu ne koristi, pa nema troška.
- **Treba prije toga:** plan-ucenja#9; spremanje u jednom koraku na poslužitelju (izmjena baze); popis poglavlja s trajanjem i zahtjevima kataloga; odluka o besplatnom planu.
- **Gotovo je kad:** nijedna stavka nema temu bez sadržaja u aplikaciji; zbroj trajanja u tjednu ne prelazi upisano vrijeme; prekid u bilo kojem trenutku ne ostavlja učenika bez plana; nijedna tema nije zakazana nakon ispita svojeg predmeta.
- **Veličina i prioritet:** L. Veza sa stvarnim sadržajem i sigurno spremanje prije lansiranja, provjera prije učenja uz lansiranje.

## 5. Prilagodba plana kad učenik kasni ili ide brže

- **Danas:** pokreće se samo kad učenik označi tjedan, a ne kad kasni. Tada sama povećava sate i ubacuje dodatne tjedne te šalje više upozorenja odjednom. Onaj tko najviše kasni ne otvara plan, pa ga prilagodba ni ne vidi. PR plan-ucenja#9 već ukida samovoljno povećanje sati.
- **Cilj za učenika:** zaostatak postaje jedna mala odluka, a ne popis propusta.
- **Kako treba raditi:**
  1. Plan se provjerava pri otvaranju ploče, najviše jednom tjedno.
  2. Neriješene stavke se ne gomilaju i nema riječi „kasniš”. Prvo pune slobodni termin.
  3. Ako to nije dovoljno, učenik dobije pitanje s tri izbora i posljedicom svakog: skrati gradivo, produži tjedan ili uzmi predah.
  4. Ništa se ne mijenja dok ne odabere. Promjenu može poništiti.
  5. Tko ide brže, bira slobodan dan, ponavljanje ili sljedeću temu. Plan ne ubacuje posao sam.
  6. Nakon stanke dulje od dva tjedna slaže se novi plan od današnjeg dana. Odrađeno ostaje, a stare neriješene stavke se ne prikazuju.
  7. Bez veze se plan samo čita. Ako su dva uređaja ponudila izbor, vrijedi prvi potvrđeni.
- **Bolje ideje:**
  - **„Skrati pametno” (preporuka).** Pri skraćivanju se prvo nude teme koje su u prošlim ispitima nosile malo bodova, uz iskrenu poruku što se time gubi. Učenik koji kasni ne može sve, a danas mu nitko ne kaže što smije pustiti. Učenik potvrđuje svaku temu, a hrvatski esej i dijelovi koji uvijek dolaze ne nude se za izbacivanje.
  - **Najavljena stanka.** Učenik unaprijed upiše tjedan školskih testova ili put. Plan se presloži prije, pa zaostatak ni ne nastane.
  - **Plan uči stvarno trajanje.** Ako poglavlja kemije redovito traju dulje od procjene, sljedeća se planiraju dulje. Zaostatak je tada posljedica krive procjene, a ne učenika.
- **Po planu:** besplatan račun dobiva novi tekući tjedan. Standard ima sva tri izbora i najavljenu stanku. Pro dodatno vidi kako je plan mijenjan i utjecaj na rezultate.
- **Treba prije toga:** funkcije 1 i 4; plan-ucenja#9; bodovi po temi. Stranica planova prilagodbu naziva „AI”, a računa se po pravilima, pa taj tekst treba ispraviti.
- **Gotovo je kad:** ponovljeno otvaranje ne mijenja plan; učenik nakon tri tjedna stanke vidi najviše jedan izbor i nijedan stari zadatak; svaka promjena ima popis što se promijenilo i poništavanje.
- **Veličina i prioritet:** M, uz lansiranje. Učenje stvarnog trajanja kasnije.

## 6. Niz dana i motivacija bez krivnje

- **Danas:** postoje tri niza. Ploča broji upis u planu ili predan ispit, tjedna poruka broji posjete, a kontrolni popis broji dane s označenom važnom stavkom. Jedan propušten dan vraća sve na nulu.
- **Cilj za učenika:** vidi da napreduje i vrati se nakon lošeg dana bez osjećaja da je sve propalo.
- **Kako treba raditi:**
  1. Učenik odabere ritam, npr. četiri dana tjedno. Početni prijedlog dolazi iz plana.
  2. Dan učenja je predan ispit, završena lekcija, završena runda igre ili deset riješenih zadataka. Samo otvaranje aplikacije nije.
  3. Prikaz je „3 od 4 dana ovaj tjedan”. Niz broji uspješne tjedne, a ne dane.
  4. Najavljena stanka i dan službenog ispita ne prekidaju niz.
  5. Neuspješan tjedan ne briše prošlost: piše „9 tjedana ukupno, novi počinje danas”.
  6. Rad bez veze ulazi u dan u kojem je obavljen, ako stigne u roku od sedam dana.
  7. Prvi tjedan nema niza, samo prvi cilj.
- **Bolje ideje:**
  - **Dokaz napretka umjesto pohvale (preporuka).** Jednom tjedno učenik vidi jedan konkretan zadatak: „Prije tri tjedna si ovo riješio krivo, u utorak točno.” Strah od ispita smanjuje dokaz da se može naučiti, a ne broj uz plamen.
  - **Najviše vrijedi ispravljena pogreška.** Nadograđuje odobrenu ideju o bodovima: pogreška je ispravljena tek kad je učenik drugi dan riješi u drugom zadatku iste teme. Tako se ne može skupljati ponavljanjem istog odgovora.
  - **Gumb „Danas ne mogu”.** Jedan dodir zatvara dan bez posljedice i ne traži razlog. Dan je zatvoren, pa sutra nema zaostatka zbog kojeg bi izbjegavao aplikaciju.
- **Po planu:** jednako za sve račune. Gost nema niza. Motivacija se ne naplaćuje i ne koristi za prodaju.
- **Treba prije toga:** funkcija 1. Odluka vlasnika „niz i dalje broji riješen ispit” ostaje: ispit uvijek računa dan.
- **Gotovo je kad:** ploča, plan, igra i poruke koriste isti izračun; nijedan tekst ne spominje izgubljeni niz; promjena vremenske zone i prelazak na ljetno vrijeme ne mijenjaju broj.
- **Veličina i prioritet:** S za jedan izračun, prije lansiranja. Tjedni ritam i dokaz napretka M, uz lansiranje.

## 7. Kontrolni popis

- **Danas:** 35 stavki, dio s datumima iz službenog kalendara, zapis na računu. Uz njih idu bodovi, razine, niz, postignuća i dvije ponude plaćenog plana. Većina stavki su opći savjeti, a „tjedan prije mature” isti je za sve, iako svaki predmet ima svoj datum.
- **Cilj za učenika:** ne propusti rok i na dan ispita zna točno što ponijeti i kad doći.
- **Kako treba raditi:**
  1. Ostaju samo obveze: prijava, dokumenti, prilagodba ispita, prijava studija, rezultati i prigovori.
  2. Svaka stavka ima službeni izvor, datum i jednu radnju. Bez objavljenog roka piše „još nije objavljeno” i gdje se objavljuje.
  3. Popis je poredan po datumu i pokazuje samo sljedeće tri stavke, ostalo na dodir.
  4. Za svaki odabrani predmet nastaje kartica ispita: datum, početak, trajanje, dijelovi i dopuštena pomagala.
  5. Kad rok prođe, stavka se skloni i kaže što još vrijedi, npr. jesenski rok.
  6. Kartica ispita radi bez veze, jer učenik je ujutro otvara ispred škole.
  7. Označeno se vidi na svim uređajima, a neuspjelo spremanje se jasno javi.
- **Bolje ideje:**
  - **Svi tvoji ispiti u kalendaru telefona (preporuka).** Jedan dodir preuzima datoteku s ispitima i rokovima odabranih predmeta. Podsjetnik tada radi i bez naše obavijesti, na svakom telefonu i bez troška. Uz datoteku piše datum provjere, jer se već preuzeta ne mijenja sama.
  - **Proba dana ispita.** Dva tjedna prije učenik jednom riješi cijeli ispit u stvarno vrijeme početka, s dopuštenim pomagalima i bez mobitela. Nepoznata situacija diže strah, a ovo je jedino što se može uvježbati.
  - **„Pitaj u školi” kao gotova poruka.** Za stavke koje ovise o školi, npr. prilagodba ispita, učenik dobije kratak tekst za ispitnog koordinatora koji kopira. Mnogi ne pitaju jer ne znaju kako.
- **Po planu:** sve besplatno. Gost vidi rokove i može preuzeti kalendar, a kvačice ostaju u pregledniku. Bez ponude plaćenog plana na ovom ekranu.
- **Treba prije toga:** checklist#6; provjera termina i svake stavke sa službenim izvorom (danas popis za prijavu ispita upućuje na e-Dnevnik, što treba potvrditi); popis dopuštenih pomagala po predmetu iz službenih uputa.
- **Gotovo je kad:** nijedna stavka nema rok bez izvora; učenik s tri predmeta vidi samo njihove datume; datoteka se otvara u kalendaru na Androidu i iPhoneu s točnim vremenom; kartica se otvara u načinu rada u zrakoplovu.
- **Veličina i prioritet:** S za čišćenje i kalendar, prije lansiranja i svakako prije 15. veljače 2027. Kartica ispita M, uz lansiranje.

## 8. Igra

Postojeći plan (`game-mode/PLAN-IGARA.md`) vrijedi: svjetovi, pokretač, trajanje i pravilo da brzina ne donosi znanje. Ovdje je samo ono što nedostaje: koja se pitanja biraju i što runda mijenja u učenju.

- **Danas:** na glavnoj grani radi samo hrvatski, s najviše 400 pitanja iz službenih ispita. Pogreške za „Ponovi pogreške” dolaze iz preglednika. Runda prekinuta bez veze ne šalje se kasnije. U otvorenim PR-ovima su još petnaest predmeta, provjera odgovora na poslužitelju, dnevna runda i objašnjenja. Banka novih predmeta nema teme, pa runda pogrešaka uzima bilo koja pitanja predmeta.
- **Cilj za učenika:** pet minuta u autobusu koje stvarno popravljaju jučerašnju pogrešku.
- **Kako treba raditi:**
  1. Učenik otvori igru i vidi jedan gumb: „Runda iz tvojih pogrešaka, 5 minuta”. Drugi predmet i vrsta su ispod.
  2. Runda ima deset pitanja: do četiri za ponavljanje, do četiri iz teme koju upravo uči i dva laka za početak i kraj.
  3. Prvi odgovor se broji u napredak. Ponovljeno pitanje u istoj rundi služi samo učenju.
  4. Kraj runde pokazuje što je popravljeno i jednu poveznicu na lekciju za najslabiju temu.
  5. Prekinuta runda nastavlja se na bilo kojem uređaju. Bez veze odgovor čeka, a točnost se ne pogađa.
  6. Bez pogrešaka nudi se runda iz zadnjeg pročitanog poglavlja. Predmet bez dovoljno pitanja se ne prikazuje.
- **Bolje ideje:**
  - **Igra ne troši ispite koje učenik još nije pisao (preporuka).** Igra koristi službena pitanja i odmah otkriva odgovor, a prva predaja istog ispita ulazi u usporedbu s drugima. Zato zadnja dva ljetna roka svakog predmeta ostaju izvan igre dok ih učenik ne preda. Kod starijih ispita na početku piše koliko je zadataka već vidio u igri, a takva predaja ne ulazi u usporedbu ako ih je više od desetine.
  - **„Siguran” ili „pogađam” uz odgovor.** Neobvezan dodir prije provjere. Točno pogađanje vraća se na ponavljanje, a pogreška u koju je bio siguran dobiva prednost. To su upravo pogreške koje učenik sam ne bi primijetio.
  - **Runda „Koji je ovo postupak”.** Za matematiku, fiziku i kemiju učenik ne računa nego bira prvi korak ili formulu. Na maturi se bodovi često gube na početku, a u autobusu se ionako ne može računati. Ta pitanja su autorska i traže pregled nastavnika.
- **Po planu:** gost nema igru. Besplatan račun: jedna runda dnevno, ukupno za sve predmete, vidi točan odgovor. Standard i Pro: neograničeno i s objašnjenjem. Nema prednosti u rezultatu za plaćene planove.
- **Treba prije toga:** game#4 do #8 tim redom, izmjena popisa predmeta u bazi i potvrda prava na korištenje pitanja, kako piše u game#4; tema uz svako pitanje i ista oznaka zadatka kao u ispitu; upis runde u zajednički zapis (baza ga već podržava). Objašnjenja iz game#8 napisao je AI, a nastavnik ih nije pregledao, pa to uz njih treba pisati.
- **Gotovo je kad:** pogreška iz ispita pojavi se u sljedećoj rundi; ispravljena pogreška nestaje i iz „Danas ponovi”; runda nikad ne sadrži pitanje iz zadržanog roka; vježba u igri ne postaje „zadnji ispit”.
- **Veličina i prioritet:** M za izbor pitanja, zadržane rokove i vezu s napretkom, uz lansiranje. „Siguran ili pogađam” S, uz lansiranje. „Koji je ovo postupak” L, kasnije.

## 9. Obavijesti i podsjetnici

- **Danas:** obavijest u pregledniku postoji samo za rokove odabranih studija, sedam dana i jedan dan prije. Tjedna poruka e-poštom je napisana, ali u repozitoriju nema rasporeda koji je pokreće. Računa dane do prvog dana mature za sve, a učeniku koji je zastao piše „svaki sat se računa”. Nakon odjave nema mjesta za ponovno uključivanje. Mjesto za obavijesti u aplikaciji učenik nema.
- **Cilj za učenika:** podsjetnik dođe kad koristi, vodi na jednu radnju i lako se ugasi.
- **Kako treba raditi:**
  1. U aplikaciji postoji popis obavijesti. On je istina, a preglednik i e-pošta samo dostavljaju.
  2. Dozvola se traži tek nakon prve korisne radnje, npr. spremljenog plana, i uz pitanje „Kad obično učiš?”.
  3. Četiri vrste, svaka sa svojim prekidačem: rokovi, plan učenja, tjedni pregled i rezultat (npr. ispravljen ključ). Rezultat je uvijek vidljiv u aplikaciji.
  4. Najviše jedna obavijest dnevno i jedan tjedni pregled. Ništa između 21 i 8 sati.
  5. Podsjetnik se ne šalje ako je učenik taj dan već učio ili je najavio stanku.
  6. Nakon tri zanemarena podsjetnika oni sami prestaju. Ponovno se uključuju na ploči.
  7. Bez dozvole ili na iPhoneu bez dodane ikone ponudi se kalendar iz funkcije 7. Ista poruka ne stiže na dva uređaja.
- **Bolje ideje:**
  - **Podsjetnik koji je već početak (preporuka).** Umjesto „Vrijeme je za učenje” piše „Tri pitanja iz kemije, 4 minute” i otvara baš njih. Najteži je prvi korak, a ovako je već odlučen. Tekst pitanja ne šalje se u obavijesti.
  - **Učenik sam napiše svoj podsjetnik.** Pri uključivanju upiše jednu rečenicu, npr. „nakon treninga, 25 minuta”. Vlastiti dogovor s vremenom i mjestom drži se lakše od naše poruke.
  - **Večer prije ispita samo mirna poruka.** Vrijeme, trajanje i što ponijeti, bez poziva na učenje. Podsjetnici za druge predmete taj dan šute.
- **Po planu:** podsjetnici i tjedni pregled učeniku su besplatni. Pro dodaje usporedbu kroz vrijeme u pregledu i tjedni izvještaj roditelju. Gost može uključiti samo rokove studija, kao danas.
- **Treba prije toga:** funkcije 1 i 6; izmjena baze za postavke i popis obavijesti; slanje u dijelovima za više od 1000 korisnika; naziv, postavke i poveznica za odjavu u svakoj poruci. **Trošak:** obavijesti u pregledniku nemaju naknadu po poruci. E-pošta ide preko vanjske usluge koja se već koristi, pa prije uključivanja treba provjeriti količinu: 5000 učenika tjedno je oko 20 000 poruka mjesečno.
- **Gotovo je kad:** isti podsjetnik ne stigne dvaput ni nakon ponovnog pokretanja; isključena vrsta prestaje isti dan i može se vratiti u postavkama; datum u poruci je prvi ispit tog učenika; dodir vodi na zadatak u jednom koraku.
- **Veličina i prioritet:** M. Prije lansiranja samo rokovi i postavke, uz lansiranje tjedni pregled i podsjetnik iz plana. Dok nisu dogovoreni sadržaj i postavke, tjedna poruka ostaje isključena.

---

## Ideje koje povezuju više funkcija

1. **Jedan red za ponavljanje.** Pogreška iz ispita, skripte ili igre ulazi u isti red i vraća se nakon 1, 3, 7 i 21 dana, a pred ispit gušće. „Danas”, igra i vježba uzimaju iz istog reda, pa učenik ne rješava istu pogrešku na tri mjesta. Povezuje 1, 3, 6 i 8.
2. **Bodovi po temi kao zajednička mjera.** Isti izračun odlučuje što je prvo u „Danas”, što se smije skratiti u planu i iz čega je sljedeća runda. Učenik svugdje dobiva isti savjet. Povezuje 3, 4, 5 i 8.
3. **Način „ispitni tjedan”.** Sedam dana prije ispita ploča, plan, igra i obavijesti zajedno prelaze na taj predmet: ponavljanje, kartica ispita, bez novog gradiva i bez ponuda plaćenog plana. Povezuje 3, 5, 7, 8 i 9.
4. **Provjera prije roka prijave.** Do 15. veljače 2027. učenik iz jednog mjesta dobije rezultat po razini, uvjet studija, stavku prijave i podsjetnik. Tu je odluku poslije teško ispraviti. Povezuje 2, 7 i 9 te kalkulator.

## Odluke

Vlasnik je 26. 12. 2026. prihvatio sve preporuke u nastavku. Izrada počinje nakon ispita i skripti.

| Pitanje | Preporuka |
|---|---|
| Što od plana učenja dobiva besplatan račun? Danas ga ne može spremiti, a odluke o planovima to ne spominju. | Spremljen tekući tjedan besplatno. Cijeli plan do ispita i prilagodba uz Standard, jer ne koriste AI. „Adaptivni plan (AI)” maknuti s popisa za Pro. |
| Smije li igra otkrivati odgovore iz ispita koje učenik još nije predao? | Ne iz zadnja dva ljetna roka. Kod starijih je dopušteno, uz oznaku na ispitu i isključenje iz usporedbe kad je viđeno više od desetine zadataka. |
| Niz po danima ili po tjednima? | Tjedni ritam koji učenik sam odabere, s najavljenom stankom. Bodovi, razine i niz u kontrolnom popisu se ukidaju. |
| Kad smijemo slati podsjetnike na učenje? | Samo kad ih učenik sam uključi, najviše jednom dnevno i s automatskim prestankom. Poruke o rokovima studija uključuju se kao i danas. |
