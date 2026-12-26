# Dogovor za šest zajedničkih tema

**Stanje: odobreno 26. 12. 2026.** Programiranje počinje tek kad vlasnik kaže da se nakon podataka prelazi na kod.

Učenik ništa od ovoga ne vidi. Dogovor određuje kako se podaci spremaju i računaju, a izgled, tok i vježbe ostaju vlastiti svakom predmetu. Polazi od onoga što već postoji u otvorenim PR-ovima, da se ne radi ispočetka.

## 1. Zapis ispita

**Postoji:** oblik `shema: 1` u `ispiti#20`, s uvozom koji staje na svaku prazninu.
**Dogovor:**
- Izvor je samo `ispitna-baza`. Aplikacija dobiva izvoz iz nje, bez ručnog prepisivanja.
- Jedan zadatak ima istu oznaku u bazi, ispitu, analizi i skripti.
- Uz ispit obvezno stoje trajanje, dijelovi, zbroj bodova, izvor i `verzija`. Uz zadatak vrsta, bodovi, tema i `stanje`.
- U ispit ulazi samo `potvrđeno`. Zadatak bez službenog ključa prikazuje se uz napomenu i ne boduje.
- Predmet smije dodati vlastita polja, a zajednička ne smije mijenjati.

**Još treba:** baza nema trajanje, temu i `stanje`; trajanja iz kataloga očitana su jednom i čekaju drugu provjeru.

## 2. Bodovanje

**Postoji:** automatsko bodovanje po vrsti zadatka i nacrt za „bod svima”.
**Dogovor:**

| Slučaj | Pravilo |
|---|---|
| izbor | puni bod ili nula |
| kratki odgovor | kad se podudara s ključem, puni bod; kad se ne podudara, učenik vidi službeni odgovor i sam označi je li imao pravo (samoprocjena) |
| više točnih, parovi, dopuna | kako piše u službenom ključu tog roka, ne po zajedničkoj pretpostavci |
| broj | tolerancija i jedinica iz ključa; zarez i točka su jednaki |
| postupak, esej | po službenim kriterijima: samoprocjena, a u Pro planu i AI prijedlog |
| službeno priznato svima | bod dobiva svatko tko je predao |
| poništeno ili bez ključa | ne ulazi ni u bodove ni u najveći zbroj |

- Boduje samo poslužitelj. Rezultat odvaja automatske bodove od procijenjenih.
- U usporedbu s drugima ulaze samo automatski bodovi, jer samoprocjena nije jednaka za sve.
- Uz predaju se čuvaju odgovori i verzija ispita. Kad se ključ ispravi, bodovi se ponovno izračunaju i učenik dobiva obavijest.

## 3. Zapis poglavlja

**Postoji:** oblik podataka u `skripte#72`. Podjela predmeta na četiri obitelji više ne vrijedi.
**Dogovor:**
- Jedno poglavlje je jedna datoteka gradiva, bez HTML-a i bez koda izgleda.
- Zajednički dio je malen: `id`, `verzija`, naslov, zahtjevi kataloga koje pokriva, lekcije, vježbe, kviz i izvori.
- Crtež, formula i zvuk navode se nazivom. Crtež je zasebna datoteka, formula je tekst u LaTeX-u, zvuk ima prijepis i podatak o pravima.
- Predmet dodaje vlastite vrste blokova, na primjer algoritam u informatici ili povijesni izvor. Prikazuje ih samo taj predmet.
- Zahtjev kataloga pokriven je tek kad ima gradivo, primjer i vježbu s obrazloženjem.
- Ispravak činjenice povećava `verzija`.

## 4. Veza predmeta i aplikacije

**Postoji:** svaki novi predmet mijenja iste zajedničke popise, pa se PR-ovi sudaraju.
**Dogovor:**
- Predmet ima jednu mapu i u njoj jednu prijavnu datoteku: naziv, razine, stanje, popis poglavlja i ispita, vlastiti prikaz.
- Aplikacija sama pronalazi prijavne datoteke. Sesija predmeta ne dira zajednički popis.
- Stanje je `u izradi`, `na pregledu` ili `objavljeno`. Učenik vidi samo objavljeno, a u `objavljeno` prebacuje vlasnik.
- Pravo pristupa ne piše u predmetu, nego ga određuje zajednički dio.

## 5. Spremanje napretka

**Postoji:** pokušaji ispita imaju tablicu na računu. Poglavlja uglavnom spremaju samo u preglednik.
**Dogovor:**
- Pet događaja za sve: `otvoreno`, `završeno`, `točno`, `netočno`, `za ponavljanje`.
- Svaki ima predmet, oznaku poglavlja ili zadatka, verziju i vrijeme. Tekst odgovora ne sprema se kao napredak.
- Istina je na računu. Preglednik čuva stanje samo dok nema mreže i za gosta.
- Kad se gost registrira, napredak iz prvog poglavlja prelazi na račun. Rezultat ispita gosta ne postaje službeni.
- Predmet sam odlučuje kako napredak prikazuje.
- Brisanje računa briše i napredak.

**Još treba:** nova tablica za poglavlja. Migracija se piše i odobrava zasebno.

## 6. Autorski kvizovi

**Postoji:** pravilo i provjera u `ispiti#25`, čeka neovisan pregled.
**Dogovor:**
- Kviz u skripti je naš, označen je kao autorski i smije imati rješenje u pregledniku.
- Provjera ga uspoređuje sa službenim ispitima i odbija preuzeto pitanje. Dopušteni broj ne povećava se da bi test prošao.
- Službeno pitanje u skripti navodi se oznakom, a otvara se iz ispita s poslužitelja.
- Predmet bira vrste vježbi. Zajednička je samo provjera.

## Kako se provodi

1. Podaci: dopuniti bazu poljima iz teme 1.
2. Nakon završenih podataka: teme 1 i 2 u modulu `ispiti`, teme 3 i 4 u `skripte`, tema 5 u `server`. Svaka je zaseban mali PR.
3. Fizika je prvi predmet koji koristi svih šest. Dogovor se tada još jednom smije ispraviti, prije ostalih predmeta.
4. Postojeći predmeti ne prepisuju se odjednom. Hrvatski, matematika i engleski prelaze zasebno, uz usporedbu bodova prije i poslije.
