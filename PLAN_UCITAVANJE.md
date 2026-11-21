# Plan bržeg učitavanja Maturiraja

**Cilj** Skratiti put od otvaranja naslovnice ili klika u izborniku do prvog čitljivog i upotrebljivog sadržaja.

**Arhitektura** Jedna Next.js aplikacija i postojeća podjela vlasništva po repozitorijima. Zajednički okvir ostaje lagan. Uvod, teži prikazi i podaci učitavaju se kada su potrebni, a čekanje se prikazuje uz dio ekrana koji se učitava.

**Tehnologije** Next.js 16, React 19, App Router. [Smjer proizvoda D6 i vlasništvo](GLAVNI_PLAN.md) · [Next.js lazy loading](https://nextjs.org/docs/app/guides/lazy-loading) · [Next.js loading UI](https://nextjs.org/docs/app/api-reference/file-conventions/loading) · [Next.js prefetch](https://nextjs.org/docs/app/guides/prefetching)

Rad je lokalan. Svaka predaja ima commit izvorne grane i zasebni zapis o integraciji. Prema postojećem nalogu, provjere aplikacije, testovi, build, lint, CI i QA dolaze nakon završetka implementacije. Za vrijeme izvedbe status je „implementirano, neprovjereno”.

## 1. Naslovnica i uvod

- [x] Izdvojiti nalog **PERF-01** u repozitoriju `naslovnica`, na `plan/perf-01-naslovnica`. Dopuštena je jedna postojeća putanja `app/page.jsx`. `preloader/app/components/IntroScreen.jsx` postojeće je podrijetlo animacije.
- [x] Ukloniti statički uvoz uvoda iz početnog puta naslovnice. Uvod traži zaseban paket tek kad stanje prvog dolaska ili parametar `intro=1` opravda prikaz. Početni prikaz omogućuje pristup sadržaju dok paket stiže.
- [x] Zadržati spremanje posjete, preskakanje i postojeći povratak te ponovno otvaranje na zahtjev. Za spor ili neuspješan uvoz omogućiti ulaz u naslovnicu i osigurati uklanjanje `intro-active`. Nedostupan localStorage omogućuje korištenje stranice, a eksplicitni parametar je prepoznat.
- [x] Predati lokalni commit `77a814ef8158d43bfc5f96fd994c293df20938e0` za jednu putanju. Mrežno ponašanje i učinak nisu mjereni.

Uvjeti kasnije provjere pokrivaju prvi i ponovni dolazak, izravan `/?intro=1`, preskakanje prije dovršenog uvoza, grešku mreže, blokiran localStorage i odjavu. U DevTools mreži provjeriti da ponovni dolazak bez zahtjeva za uvodom izostavlja njegov paket. Nakon završetka ili preskakanja provjeriti pomicanje stranice, navigaciju i postojeće radnje naslovnice.

## 2. Čekanje na odabrani ispit i poglavlje

- [ ] Nasloniti se na `skripte` uzor, `app/skripte/hrv/[chapter]/loading.jsx` i `app/skripte/hrv/[chapter]/ChapterClient.jsx`. Popis skripti zadržava sažetak, a veliki sadržaj dolazi po odabiru. Vlasnik `skripte` odabire prvo drugo područje prema snimci učitavanja.
- [ ] U `ispiti` razdvojiti katalog predmeta i rokova od punog sadržaja, priloga i audiozapisa. Na izabranom ekranu dodati prikaz učitavanja s nazivom predmeta i okvirom zadatka, uz odvojenu poruku za grešku ili nedostupnost. Zadržati privatan poslužiteljski dohvat ključa i izolaciju pokušaja. Povezati s nalogom 3 prije promjena na preklapajućim putanjama.
- [ ] Na naslovnici nakon mjerenja odvojiti teže sekcije ispod prvog prikaza gdje to smanjuje početni paket. Sačuvati sidra, stabilan raspored i postojeću semantiku. Tu promjenu predati kao novu karticu vlasniku `naslovnica`.

Kasnija provjera obuhvaća izravan URL, povratak iz rezultata na lekciju, sporu mrežu, nedostupne medije i očuvanje nacrta. Snimka mreže mora razlikovati gotov okvir, zahtjev za sadržaj i zahtjev za medije.

## 3. Priprema naredne rute i mjerenje učinka

- [ ] Uskladiti s vlasnikom zajedničke navigacije iz naloga 5. Početi s poveznicama „Nastavi učiti” i najvjerojatnijim izravnim ulazom u odabrani predmet. Koristiti ugrađeni Next `Link` i pripremu pri namjeri gdje automatska priprema stvara višak. Ograničiti istodobno dohvaćanje na sporoj mreži. Osobni rezultat, puna banka zadataka i audio čekaju stvarni odabir.
- [ ] Na završnoj provjeri bilježiti LCP i veličinu početnog JavaScripta naslovnice. Za ispit i skriptu bilježiti vrijeme od klika do vidljive radne površine i do prvog čitljivog zadatka ili poglavlja. Usporediti prvi i ponovni dolazak kroz isti mobilni profil. Uz rezultate sačuvati uvjete mreže i uređaja.

Prva predaja rješava uvod na naslovnici. Brojevi ubrzanja pripadaju mjerenju, a prikazi čekanja i priprema drugih ruta ostaju zasebne izvedbene kartice.
