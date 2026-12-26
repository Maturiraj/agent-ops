# Plan interaktivnih dijelova

**Odobreno 26. 12. 2026.** Svaki se dio izrađuje jednom, a ispiti i skripte pozivaju ga imenom i daju mu podatke. Jedna sesija radi prva dva dijela. Ostali dolaze na red sa svojim predmetima.

| # | Dio | Gdje se koristi | Stanje |
|---|---|---|---|
| 1 | Crtež: dodir, povećanje, pomicanje i okretanje | svi predmeti | odobrena izrada |
| 2 | Graf s klizačima | matematika, fizika, kemija | odobrena izrada |
| 3 | Tijelo u prostoru | matematika, kemija | kasnije |
| 4 | Karta sa slojevima | geografija, povijest | kasnije |
| 5 | Vremenska crta | povijest, književnost | kasnije |
| 6 | Tekst s označavanjem i bilješkama | jezici, sociologija | kasnije |
| 7 | Proces ili pokus korak po korak | biologija, kemija, fizika | kasnije |
| 8 | Spajanje i slaganje redoslijeda | svi predmeti | kasnije; polazi od postojećih dijelova u `ispiti` |

## Što već postoji

- Skripte iz matematike imaju klizače, grafove, povlačenje točaka i kalkulatore. Kod je u svakom poglavlju zaseban.
- Ispiti iz matematike imaju uvećanje crteža, kalkulator i ploču za skiciranje.
- U ostalim ispitima slika se samo prikazuje.

## Dva načina rada

- **Ispit:** dio pomaže gledati, ali ne pokazuje odgovor, izračun ni pomoć. Klizači nisu dostupni ako bi otkrili rješenje.
- **Skripta:** dostupni su klizači, objašnjenja i pokušaji.

Rješenje se ne šalje u preglednik ni u jednom podatku koji dio primi u ispitu.

## Pravila

1. Zajednički kod je u `components/ui/interaktivno/` u repozitoriju `app`. Sadržaj ostaje u svojem modulu.
2. Izgled i boje su u [pravilima crtanja](PRAVILA-CRTEZA.md). Uzor za ponašanje je [ogled](ogledi/interaktivni-crtez.html).
3. Radi dodirom, mišem i tipkovnicom na 375 i 1280 px, u svijetloj i tamnoj temi. Listanje stranice prstom ne smije zapeti na crtežu.
4. Bez nove biblioteke dok se ne pokaže da je potrebna.
5. Postojeća poglavlja i ispiti zasad se ne mijenjaju. Prelaze na zajednički dio jedan po jedan, u zasebnim PR-ovima.
6. PR-ovi su nacrti prema grani `plan/v1-integracija`. Vlasnik isprobava svaki dio prije spajanja, a provjerava ga neovisna sesija.
