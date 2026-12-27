# Pravila za skripte i ispite

Prvi dio je vlasnikov nalog od 26. 12. 2026. i obvezan je za sve sesije. Drugi dio su dopune koje je vlasnik prihvatio istoga dana. Treći dio su prijedlozi i ne vrijede dok ih vlasnik ne odobri.

## A. Vlasnikova pravila

### 1. Tko što radi
- Jedan predmet ima jednu sesiju. Prije početka provjeri otvorene PR-ove i grane za taj predmet. Ako netko već radi na njemu, stani i javi.
- Samo jedna sesija spaja PR-ove, i to tek kad Daniel odobri. Ostale otvaraju PR i javljaju da je spreman.
- Najviše 3 otvorena PR-a po predmetu. Novi ne otvaraj dok se stari ne riješe.

### 2. Izvori, ovim redom
- Ispitni katalog NCVVO-a za 2027.
- Stvarni ispiti i službena rješenja.
- `podaci/analiza/<PREDMET>/Katalog.csv` i `Plan.csv`.
- Stare skripte: samo za primjere, objašnjenja i ideje za vježbe. Njihova podjela poglavlja ne vrijedi ako se razlikuje od plana.
- Svaku činjenicu provjeri u izvoru. Ako izvora nema, označi je za nastavnika. Ne izmišljaj brojke, korisnike ni učestalost na maturi.

### 3. Redoslijed rada
1. Usporedi plan s katalogom i ispitima. Popiši što nedostaje.
2. Napravi jedno ogledno poglavlje.
3. Čekaj Danielovo odobrenje.
4. Tek tada radi ostala poglavlja, u malim PR-ovima.

### 4. Svako poglavlje ima
- popis stavki kataloga koje pokriva (npr. SOC-09-001)
- kratko objašnjenje, primjer i čestu pogrešku
- vježbe s obrazloženjem svakog odgovora
- oznake ispitnih zadataka uz gradivo, bez prenošenja ispitnih ključeva u kod
- izmiješane odgovore, tako da točan nije uvijek na istom mjestu

### 5. Kod
- Izgled, kviz, kartice, spremanje napretka i prijava greške zajednički su kod. Poglavlje sadrži samo gradivo.
- Plan korisnika dolazi iz računa. Cijene i datumi ispita stoje na jednom mjestu.
- Ne povećavaj dopušteni broj u provjeri ispitnih ključeva da bi test prošao.

### 6. Provjera prije javljanja
- Povuci svježi `main` i pokreni `node ../app/scripts/integration/provjeri-modul.mjs skripte`.
- Otvori poglavlje na 375 i 1280 px. Riješi dio kviza i pričekaj 10 sekundi: ništa se ne smije izbrisati.
- Provjeri račun bez plana, Standard i Pro.
- Sesija koja spaja prvo probno spoji sve spremne PR-ove zajedno i ponovi testove.

### 7. Predmet je gotov kad
- su pokrivene sve stavke kataloga
- testovi prolaze
- ga je pregledao nastavnik, s imenom i datumom
- ga je Daniel odobrio za objavu

Autor ne može sam odobriti svoj rad.

### 8. Javljanje
Najviše 10 redaka: što je gotovo, što nije provjereno, što blokira i koja se odluka traži od Daniela.

### 9. Štednja tokena
- Što može skripta, ne radi AI. Python: katalog, ispiti, pokrivenost, tablice. Node: slaganje poglavlja, testovi, preglednik.
- Prvo pogledaj postoji li već alat u `podaci/alati` i `skripte/scripts`. Nadogradi ga, ne piši novi.
- AI piše samo gradivo: jedna JSON datoteka po poglavlju (stavke kataloga, objašnjenje, primjer, česta pogreška, pitanja, obrazloženja, izvori). HTML i JSX ne piše ručno.
- Ne čitaj cijela poglavlja. Nađi redak pretragom i čitaj najviše 100 redaka oko njega.
- Skripte ispisuju samo sažetak i greške, najviše 30 redaka. Ostalo ide u datoteku.
- Ista izmjena u više od 3 datoteke radi se skriptom. Prvo je isprobaj na jednoj.
- Izvor pročitaj jednom i spremi bilješku s poveznicom i stranicom u `podaci/analiza/<PREDMET>`.
- Manji model: prijepis, formatiranje, označavanje. Jači model: objašnjenja, provjera činjenica i konačni pregled.
- Tijekom rada pokreći samo testove svog modula. Sve testove pokreni jednom, prije PR-a.
- Jedan PR nosi 3 do 5 poglavlja, a ne jedan sitni ispravak.
- Ako isti pokušaj ne uspije dvaput, stani i javi što blokira.

### Prvi zadatak
Alati: pokrivenost (Python), slaganje (Node), provjera sadržaja (Node) i probno spajanje (Python). Zatim sociologija: usporedba 12 spojenih poglavlja s `Plan.csv` i `Katalog.csv`. Skripta se ne mijenja, a novi predmeti se ne otvaraju dok Daniel ne odobri novu podjelu.

## B. Prihvaćene dopune

1. **Ispiti imaju vlastita pravila.** Tekst, bodovi, trajanje i prilozi doslovno su iz službene knjižice. Ključ svakog zadatka potvrđuju dva neovisna čitanja. Rješenja su samo na poslužitelju i u privatnom repozitoriju. Djelomični bodovi slijede službeni ključ. Ispit s ijednom nepotvrđenom česticom ne objavljuje se.
   Zadatak je spreman tek kad ima:
   - cijeli tekst, ponuđene odgovore, upute i polazni tekst
   - tablice, grafove, sheme, geometriju i formule koje sami slažemo i crtamo
   - izvornu sliku samo ako je fotografija, umjetničko djelo, povijesni izvor, karikatura ili karta, te sjenčani dio realistične ilustracije ([pravilo](PRAVILA-CRTEZA.md))
   - bodove za svako pitanje i podzadatak iz službene knjižice ili ključa, sa zapisanim izvorom i zbrojem jednakim službenom ukupnom broju
   - **Formule su doslovne:** uspravni razlomak ostaje uspravan, kosi kosi, a mješoviti broj mješovit. Ništa se ne krati, ne preslaguje i ne pretvara u drugi zapis. Skripta uspoređuje zapis s PDF-om, a razlike idu na popis za pregled. Font smije biti naš.
   - **Vrsta zadatka** određuje se skriptom iz ponuda, ključa, upute i bodova. Nepoznata ili nesigurna vrsta ide na popis.
   - **Raspored otvorenih zadataka** (odobren 26. 12. 2026.):
     - kratki odgovor: tekst, prikaz, bodovi i crta za upis; natpis „Odgovor:” samo ako ga ima knjižica
     - zadatak s postupkom: posebno polje za postupak, s napomenom da se ne boduje automatski, i posebno polje za odgovor
     - crtanje: polje za crtanje i gumb „Obriši crtež”
     - pisani sastav, sažetak i esej: upute, polazni tekst koji se može sklopiti, izvor, smjernice, polje za pisanje i broj riječi

     Boje i ukrasi nisu dio ove odluke, završni izgled radi se na kraju.

   Slika cijelog zadatka ne prikazuje se učeniku. Prvo se dovršavaju ispiti 2020.–2026., zatim stariji po istom mjerilu.
2. **Tri stanja predmeta:** „u izradi”, „spremno za nastavnika”, „odobreno za objavu”. Čekanje nastavnika ne zaustavlja rad na drugom već odobrenom predmetu.
3. **Ogledno poglavlje i ogledni ispit ima svaki predmet.** Vlasnik ih odobrava na mobitelu prije ostatka predmeta. Zamjenjuje raniju dopunu o jednom poglavlju po obitelji.
4. **JSON ima mjesto za crteže, formule, zvuk i interaktivne dijelove.** Izrađuju se kao zajedničke komponente i pozivaju imenom.
5. **Miješanje odgovora ima iznimke:** brojčani niz, kronologija i odgovori poput „ništa od navedenog” zadržavaju redoslijed.
6. **Autorski kvizovi u skriptama** označeni su kao takvi, a provjera ih uspoređuje sa službenim ispitima. Dopušteni broj se ne povećava.
7. **Objava i baza** nisu dio spajanja: svako izdanje i svaka migracija traže zasebno odobrenje.

## C. Prijedlozi (čekaju odobrenje)

1. **Postojeća pregledana poglavlja ne prepravljaju se u novi oblik** samo radi oblika. Pretvaraju se skriptom kad ih ionako treba mijenjati.
2. **Predmet ima vlastitu datoteku za registraciju,** da PR-ovi ne mijenjaju isti popis.
3. **Promjena kataloga ili ispravak ključa** pokreće ponovnu provjeru samo pogođenih stavki, s datumom i izvorom.

## Ispit po ispit

Odluka vlasnika od 27. 12. 2026. Prvo 2024.–2026. za sve predmete, zatim stariji ispiti.

1. **Upis:** svi podaci jednog ispita, s popisom onoga što nedostaje.
2. **Crteži i prikaz:** prikazi koji nedostaju i izvoz cijelog ispita.
3. **Završna provjera:** druga sesija gleda svaki zadatak uz stranicu knjižice i službeni ključ. Odjednom provjerava tekst, isticanja, prilog, ponude, polja za odgovor, odgovor i bodove, te snimke i zbroj bodova.
4. **Ispravci** u jednom krugu, pa ponovni pregled samo popravljenih mjesta.

Ispit je **gotov** kad ima sve priloge koje knjižica traži i kad završna provjera nema bitnih nalaza. Tablice i testovi sami to ne dokazuju. Za svaki ispit bilježe se vrijeme rada i broj nalaza. Sitnice koje ne mijenjaju sadržaj, npr. broj crta za pisanje, rješavaju se na kraju.
