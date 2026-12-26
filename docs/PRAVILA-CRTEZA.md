# Pravila crtanja

Uzor su crteži iz matematičkog simulatora: `content/simulator/mat/` u modulu `sadrzaj` (odluka vlasnika, 26. 12. 2026.).

## Preuzima se iz matematike

1. Crtež je SVG u kodu, a ne slika iz knjižice. Izvorna slika ostaje samo za fotografije, umjetnička djela, povijesne izvore i karikature.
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

Prije masovne izrade vlasnik odobrava po jedan ogledni crtež svake vrste.
