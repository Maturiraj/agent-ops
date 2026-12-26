# Workflow predmeta

**Odobreno 26. 12. 2026.** Posebni koraci na karticama predmeta ostaju prijedlog do odobrenja nacrta tog predmeta.

Isti redoslijed vrijedi za svaki predmet, a sadržaj koraka određuje [kartica predmeta](../predmeti/README.md). Sljedeći korak počinje tek kad prethodni ima dokaz na GitHubu i, gdje piše, vlasnikovo odobrenje.

## Prije prvog predmeta: zajednički temelj

Jednom se dogovori sve iz dokumenta [Zajednički temelj](ZAJEDNICKI-TEMELJ.md). Dok ondje stoji otvorena stavka s oznakom „koči izradu”, nijedan predmet ne prelazi u korak 5.

## Koraci

| # | Korak | Ulaz | Tko radi | Rezultat na GitHubu | Prelazi dalje kad |
|---|---|---|---|---|---|
| 1 | **Podaci** | službeni katalog, knjižice, ključevi, snimke | skripta, pa provjera modelom | pitanja i odgovori u `ispitna-baza`, stanje i praznine u `podaci` | broj čestica i bodova odgovara knjižici, uzorak nema grešaka ključa, svaka praznina ima razlog |
| 2 | **Analiza** | korak 1, plan predmeta, javni izvori | sesija predmeta | `podaci/analiza/<PREDMET>/Analiza-predmeta.md` | najviše 4 stranice, svaka brojka iz skripte, najviše 3 pitanja za vlasnika |
| 3 | **Nacrt skripte i ispita** | analiza i kartica | sesija predmeta | `agent-ops/predmeti/<PREDMET>-nacrt.md` i pomična skica | **vlasnik odobrio na mobitelu** |
| 4 | **Ogled** | odobreni nacrt | sesija predmeta | jedno poglavlje i jedan ispit, zaseban PR | radi na 375 i 1280 px, napredak se sprema, **vlasnik odobrio** |
| 5 | **Izrada** | odobreni ogled | sesija predmeta | PR-ovi s 3 do 5 poglavlja, pa ispiti | svaka stavka kataloga ima gradivo, primjer, vježbu i obrazloženje |
| 6 | **Pregled** | cijeli predmet | neovisna sesija, zatim nastavnik | popis nalaza i ispravci | nastavnik potvrdio, uz datum; ime se ne objavljuje |
| 7 | **Objava** | pregledan predmet | sesija koja spaja | izdanje i provjera javne verzije | **vlasnik odobrio izdanje** |

## Pravila prijelaza

- Bez dokaza na GitHubu korak nije gotov. Poruka u razgovoru nije dokaz.
- Korak se ne preskače i ne radi unaprijed „da se ne čeka”.
- Kad se pokaže greška u ranijem koraku, vraća se na njega i ispravlja izvor, a ne posljedica.
- Najviše dva predmeta istodobno u koracima 2 do 5. Treći počinje kad jedan prođe korak 5.
- Istodobno rade najviše četiri sesije: podaci, provjera i dva predmeta.
- Iznimka dok traje unos ispita: na podacima rade četiri sesije (tri unose, jedna provjerava), a svaki predmet ima jednog autora.
- Promjena zajedničkog temelja usred izrade traži popis pogođenih predmeta i vlasnikovu odluku.

## Nacrt predmeta sadržava

1. **Skripta:** tok jedne lekcije od otvaranja do kraja, vrste vježbi, alati, crteži, način ponavljanja, podjela poglavlja.
2. **Ispit:** tok od početnog zaslona do rezultata, raspored zadatka, pomagala, bodovanje, vježba pogrešaka.
3. **Izgled:** četiri zaslona na 375 px: lekcija, vježba, zadatak u ispitu, rezultat.
4. **Razlika:** tri stvari koje ovaj predmet ima, a drugi nemaju.
5. **Ponovna uporaba:** što se preuzima iz postojećeg gradiva i otvorenih PR-ova, a što se odbacuje.
6. **Trošak:** što radi skripta, što model i procjena broja PR-ova.

## Gdje se što sprema

| Što | Gdje | Vidljivost |
|---|---|---|
| pravila, workflow, kartice, nacrti | `agent-ops` | javno |
| katalozi, planovi, veze zadatka i ishoda, stanje, praznine | `podaci` | javno, bez teksta pitanja i bez rješenja |
| doslovna pitanja, odgovori, bodovi, stare HTML skripte | `ispitna-baza` | privatno |
| izvorni PDF-ovi i snimke | poveznica i otisak u `podaci`, datoteke u zasebnim repozitorijima | poveznice javno, datoteke privatno |
| gradivo za učenika | `skripte`, `sadrzaj` | javno |
| kod ispita | `ispiti` | javno |

Sve se sprema isti dan, i kad nije gotovo. Nedovršeno ide u nacrt PR-a s kratkim stanjem. Ništa ne smije postojati samo u razgovoru ili na računalu sesije.
