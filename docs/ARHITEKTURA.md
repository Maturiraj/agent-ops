# Što arhitektura još treba

Pregled od 26. 12. 2026. Stanje je očitano iz koda (`app` na `plan/v1-integracija`, moduli na `main`), osim gdje piše „nepoznato”. Prijedlozi vrijede kad ih vlasnik odobri. Dok traje rad na podacima, ovdje se samo dogovara, ne programira.

## A. Prije izrade predmeta

| # | Što | Zatečeno | Prijedlog |
|---|---|---|---|
| 1 | Zajednički zapisi | šest otvorenih tema u [zajedničkom temelju](ZAJEDNICKI-TEMELJ.md) | dogovoriti ih u jednom kratkom dokumentu |
| 2 | Jedan izvor istine | ista pitanja i ključevi žive u više repozitorija i razlikuju se | baza je izvor, aplikacija dobiva samo izvezene podatke, ručno prepisivanje prestaje |
| 3 | Verzija sadržaja | ispiti je djelomično imaju, skripte nemaju | svako poglavlje i ispit nose verziju, da ispravak ne pokvari stare rezultate |
| 4 | Gradivo odvojeno od koda | skripte imaju oko 60 MB i 31 datoteku veću od 500 KB, dio poglavlja je cijela stranica u okviru | gradivo kao podaci, predmet crta vlastiti izgled |
| 5 | Formule | nema zajedničkog alata za matematički zapis | jedan alat za matematiku, fiziku i kemiju, izgled ostaje vlastit |
| 6 | Napredak | mnogo poglavlja sprema stanje samo u preglednik | napredak na računu, preglednik samo kao pričuva bez mreže |

## B. Da se ne pokvari ono što radi

| # | Što | Zatečeno | Prijedlog |
|---|---|---|---|
| 7 | Otvoreni PR-ovi | više od stotinu, popis je u [stanju rada](STANJE-RADA.md) | za svaki: spojiti, preraditi ili zatvoriti; tek onda novi |
| 8 | Zaštita glavnih grana | u provjerenim repozitorijima nije uključena | spajanje samo kroz PR sa zelenom provjerom |
| 9 | Provjera u pregledniku | testova ima puno, ali u provjeri aplikacije nema prolaska kroz stvarni preglednik | pet glavnih putova: gost, registracija, lekcija, ispit, pretplata, na 375 px |
| 10 | Tipovi i pravila koda | stroga provjera tipova je isključena, a lint nije u provjeri | uključiti za nove dijelove, stare postupno |
| 11 | Nekorištene ovisnosti | najmanje dva paketa bez pronađenog uvoza | provjeriti i ukloniti |

## C. Prije lansiranja

| # | Što | Zatečeno | Prijedlog |
|---|---|---|---|
| 12 | Probno okruženje | nepoznato | odvojena adresa i baza za probu svakog izdanja |
| 13 | Kopija i vraćanje baze | nepoznato | redovita kopija i jednom isprobano vraćanje |
| 14 | Kvarovi | dojava je u izradi | upozorenje vlasniku kad padne prijava, ispit ili naplata |
| 15 | Stranice za pogrešku | nađena je samo jedna, za poglavlja hrvatskog | vlastita stranica za kvar i za nepostojeću adresu |
| 16 | Pravne stranice | nisu nađene | uvjeti, privatnost i podaci izdavača, pregledao pravnik |
| 17 | Tražilice | karta stranica nije nađena | karta stranica i opisi za besplatna poglavlja |
| 18 | Opterećenje | nije mjereno | proba za svibanj i lipanj, kad svi vježbaju istodobno |
| 19 | Pristupačnost | djelomično | tipkovnica, kontrast i čitač zaslona u svakom predmetu |

## Redoslijed

Podaci → A → čišćenje PR-ova (7) i zaštita grana (8) → fizika kao ogled → ostali predmeti. Skupina C radi se usporedno s izradom, a mora biti gotova prije lansiranja.
