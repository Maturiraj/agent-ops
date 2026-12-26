# Plan skripti za izradu

**Odobreno 26. 12. 2026.** Jedna sesija radi svih jedanaest skripti ovim redom, nakon što izvori budu spremljeni i provjereni. Odobrena je izrada alata, ne masovna izrada poglavlja i ispita: ona čeka potvrđene oglede i odobreno ogledno poglavlje.

| # | Skripta | Što daje | Osnova |
|---|---|---|---|
| 1 | Veza zadatka i ishoda | prijedlog ishoda uz razlog i sigurnost; model rješava samo nejasne | `podaci/alati/tragovi_ishoda.py`, `ishodi.py` |
| 2 | Pokrivenost | stavke kataloga bez gradiva, primjera, vježbe ili ispitnog zadatka | `podaci#3` |
| 3 | Provjera poglavlja | prazna polja, krive oznake kataloga, prepisano ispitno pitanje, položaj točnog odgovora | `skripte/scripts/skripte-audit.mjs` |
| 4 | Slaganje poglavlja | poglavlje iz jedne datoteke JSON; proba samo na sociologiji | `skripte/scripts/skripta-emit.mjs` |
| 5 | Provjera u pregledniku | poglavlje i ispit na 375 i 1280 px, s riješenim dijelom i popisom grešaka | `ispiti/scripts/qa/` |
| 6 | Isti i slični zadaci | skupine ponovljenih zadataka kroz godine i razine | novo, privatno |
| 7 | Priprema objašnjenja | zadatak, ključ i odlomak gradiva za model, zatim provjera slaganja s ključem | novo, privatno |
| 8 | Snimke slušanja | početak svakog zadatka i manja snimka za mobitel | `podaci/alati/eng_vremena.py`, `eng_ponavljanje.py` |
| 9 | Slike za aplikaciju | manja slika, provjera čitljivosti i upozorenje na sliku koja odaje odgovor | novo, privatno |
| 10 | Učestalost tema | broj zadataka i bodova po temi i godini | nakon skripte 1 |
| 11 | Stanje na GitHubu | oznake i obavljeni koraci na zadacima s ploče | `agent-ops/alati/stanje_rada.py` |

## Pravila

- Prvo se nadograđuje postojeći alat. Novi se piše samo kad odgovarajućeg nema.
- Alat koji čita pitanja ili rješenja, i njegov ispis, ostaju u privatnom repozitoriju.
- Bez plaćenih API poziva. Skripta priprema ulaz, a tekst pišu podagenti.
- Program ne proglašava prijedlog potvrđenim. Točnost se mjeri na uzorku koji autor nije vidio, uz broj pogodaka, pogrešaka i preskočenih.
- Svaka skripta ima test s ispravnim i pokvarenim primjerom, ispis do 30 redaka i kratku uputu.
- Skripta mora raditi za sve predmete ili ispisati koje ne podržava i zašto.
- PR-ovi su nacrti, najviše tri otvorena istodobno po repozitoriju. Provjerava ih neovisna sesija, a spajaju se nakon vlasnikova odobrenja.
