# Pravila crtanja

Uzor su crteži iz matematičkog simulatora: `content/simulator/mat/` u modulu `sadrzaj` (odluka vlasnika, 26. 12. 2026.).

## Preuzima se iz matematike

1. Crtež je SVG u kodu, a ne slika iz knjižice. Izvorna slika ostaje samo za fotografije, umjetnička djela, povijesne izvore, karikature i karte.
   - U realističnoj sjenčanoj ilustraciji, npr. organu ili životinji, sjenčani dio ostaje izvorna slika, a slova, brojeve, nazive i strelice crtamo mi. Slika se ne dorađuje. Graf, shema, tablica, dijagram i linijski crtež crtaju se u cijelosti; kad je dvojbeno, crta se.
   - Karta ostaje cijela izvorna slika, s izvornim natpisima, brojevima, strelicama i legendom. Ne precrtava se i ne dorađuje. Sitni natpisi čitaju se povećanjem na dodir, a podloga je bijela i u tamnoj temi.
   - Crtež koji ne uspije iz dva pokušaja privremeno je izvorna slika, izrezana bez teksta zadatka. Ide na popis „nacrtati poslije” i ne zadržava ispit.
2. Crtež izrađuje skripta iz službenog PDF-a. Ništa se ne crta slobodno, ne dodaje ni ne izostavlja. Oblici, brojevi, slova, odnosi i smjer osi jednaki su izvorniku.
   - Ako je crtež u PDF-u zapisan linijama, skripta preuzima točne linije i oznake.
   - Ako je umetnut kao slika, skripta je pretvara u linije, a oznake se prepisuju na ista mjesta.
3. Boje su varijable teme (`--text`, `--muted`, `--blue`, `--red`, `--gold`, `--green`), pa crtež radi u svijetloj i tamnoj temi.
4. Skripta uspoređuje svaki crtež s izvornikom piksel po piksel. Linija ili oznaka viška ili manjka znači da crtež nije spreman.
5. Crtež ne otkriva rješenje. Ako učenik sam crta, prikazuje se prazna podloga, a rješenje ostaje na poslužitelju.
6. Crtež se iscrta u obje teme. Uzorak i sve što skripta ne potvrdi pregledava sesija koja ga nije izradila.

## Popravlja se u odnosu na matematiku

1. Ista vrsta crteža ima iste boje u svim ispitima.
2. Crtež se na širini od 375 px može povećati, pa su i sitne oznake čitljive.
3. Tablica je prava HTML tablica, a ne crtež.
4. Svaki crtež ima kratak tekstni opis koji ne odaje odgovor.
5. Crtež koji koristi više podzadataka sprema se jednom.
6. Postojeći crteži matematike prolaze istu usporedbu s izvornikom.

## Boje

Svaka boja ima istu ulogu u svim predmetima.

| Boja | Uloga | Svijetla tema | Tamna tema |
|---|---|---|---|
| Osnovna | osi, obrisi i oznake | `#0f1428` | `#e8eaf2` |
| Plava | glavni objekt | `#2459bd` | `#6ba3f5` |
| Zelena | drugi objekt | `#17703f` | `#45d183` |
| Crvena | sila, napon ili važna veličina iz teksta | `#b8322a` | `#f27a76` |
| Zlatna | mjere, kutovi i smjer struje | `#8a560c` | `#e8b04a` |
| Siva | pomoćne crte i nevidljivi bridovi | `#5d6680` | `#98a0b8` |
| Siva za mrežu | mreža | `#d5d9e2` | `#343846` |
| Narančasta | samo ono što je učenik odabrao | `#d9480f` | `#ff8a4c` |

- Crte ostaju pune ili isprekidane kao u izvorniku.
- Boja ne smije isticati ono što se u zadatku pita.
- Ako boja u izvorniku nosi značenje, npr. na karti ili uz indikator, zadržava se.
- Karte i crteži s obojenim plohama ostaju na bijeloj podlozi i u tamnoj temi.

## Interaktivnost

1. Crtež se otvara jednak izvorniku, osim boja teme. Mijenja ga tek učenik, a jedan gumb vraća početni prikaz.
2. Učenik može dodirnuti dio crteža, povećati ga, pomicati i okretati. Isto radi mišem, tipkovnicom i gumbima.
3. U ispitu dodir pokazuje samo naziv dijela. Naziv ne smije odavati odgovor. U skripti može otvoriti i objašnjenje.
4. Geometrijsko tijelo okreće se u prostoru ako za njega postoji prostorni model. Početni prikaz modela mora biti jednak izvorniku. Ostali se crteži okreću u ravnini, a oznake ostaju uspravne.
5. Crtež koji se ne može podijeliti na dijelove može se samo povećati, pomicati i okretati.
6. Interaktivnost je zajednička komponenta. Izrađuje se unaprijed na postojećim crtežima matematike, a uz precrtane crteže dodaje se nakon što prođu provjeru. [Plan](PLAN-INTERAKTIVNO.md)
7. Precrtan crtež odmah se može povećati, pomicati i okretati. Dijelovi za dodir označavaju se nakon što su svi crteži precrtani, predmet po predmet i samo gdje pomažu učenju.

Vlasnik je 26. 12. 2026. odobrio probu 12 crteža i izradu svih crteža 2020.–2026. Uspoređuje se datoteka koju vidi učenik, a crtež koji ne prođe ide na popis za pregled. Prag se ne diže.
