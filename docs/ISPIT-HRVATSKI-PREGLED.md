# Hrvatski ispit: što već postoji

Pregled koda 26. 12. 2026. Čitano: `ispiti` main f86e1e3, PR ispiti#18 (2f628f3) i grana `feat/bod-svima` (37586b7). Usporedba sadržaja s bazom ispita na eb57686. Simulator je otvoren lokalno, s probnim računom i planom Standard, na 1280 i 375 px. Rezultati nakon predaje, esej i sažetak pregledani su samo u kodu.

Kod je u `app/discere/hrvatski/simulator/`.

## Ostaje, ne radi se ponovno

| Dio | Što radi |
|---|---|
| Tok ispita | odabir načina, odbrojavanje, pitanja, predaja, rezultati |
| Prekid | odgovori i rok predaje spremaju se, ispit se nastavlja nakon osvježavanja |
| Snalaženje | mreža pitanja, oznake, prečaci na tipkovnici, zasebna traka na mobitelu |
| Vježbanje | odgovor po pitanju, obrazloženje i zašto su ostali odgovori netočni |
| Odabir pitanja | po temi, greške, spremljena, dnevni izazov, prilagođeni trening |
| Esej i sažetak | tekstovi, smjernice, brojač riječi, sat, spremanje |
| Račun | sinkronizacija, povijest, statistika po temama |
| Pristupačnost | tamni način, prilagodba za daltoniste i disleksiju |

Sadržaj: 64 ispita (2010. do 2025.), 4815 pitanja. Svako ima ključ, temu i obrazloženje. Tu su i 64 eseja i 6 sažetaka.

## Već napisano, nije spojeno

Bodovanje na poslužitelju za hrvatski (ispiti#18) i bod svima za poništena pitanja (`feat/bod-svima`). Nastavlja se od tih grana, ne od početka.

## Treba popraviti

| Nalaz | Rješenje |
|---|---|
| 397 od 4460 uspoređenih ključeva ne slaže se sa službenima, još 22 su nejasna | ispravak iz baze, skriptom |
| Nema ljetnog ni jesenskog roka 2026. | uvoz iz baze |
| 2010. do 2014. ima 1903 pitanja, u bazi je 2080 čestica; povezivanje je izostavljeno ili pretvoreno u izbor | uvoz izvornih zadataka |
| Povezivanje ne ulazi u rezultat | bodovanje po čestici |
| Polazni tekst kopiran je uz svako pitanje | jedan zapis teksta za skupinu pitanja |
| Trajanje i bodovna skala upisani su u kod po godinama | podaci iz knjižice tog roka |
| Granice ocjena 90/75/60/50 približne su i iste za sve rokove | službeni pragovi roka, a gdje ih nema to se napiše |
| Test, esej i sažetak ne daju zajednički rezultat | zbroj po službenim dijelovima: 62 + 30 + 18 od 2023. |
| AI ocjenjuje esej od 20, a sažetak od 10 bodova | službene ljestvice: 30 i 18 od 2023. |
| Uputa za esej traži 350 do 500 riječi za sve godine | od 2023. najmanje 440, ranije prema katalogu tog roka |
| Jedinstveni ispit 2025. uz esej nosi oznaku „Razina B” | ukloniti oznaku |
| Početna dvaput nudi isti preporučeni ispit | ostaje jedna kartica |

## Odobreni smjer

1. Postojeći hrvatski ispit ostaje. Mijenjaju se podaci i bodovanje, ne piše se nova aplikacija.
2. Drugi predmeti mogu preuzeti nevidljive dijelove: spremanje i nastavak, sat, predaju, bodovanje na poslužitelju. Prikaz zadatka i izgled ostaju vlastiti.
3. Redoslijed: potvrđeni podaci, bodovanje na poslužitelju, ispravak ključeva, rokovi 2026., povezivanje, zajednički rezultat.

Vlasnik je smjer odobrio 26. 12. 2026.

## Temelj za ostale jezike

Redoslijed: hrvatski do kraja, izdvajanje zajedničke mehanike, engleski kao provjera da mehanika radi za drugi jezik, zatim ostali.

| Polazi od | Jezici | Što preuzima |
|---|---|---|
| engleskog | njemački, francuski, španjolski, talijanski kao strani jezik (TAL) | čitanje, slušanje, pisanje |
| hrvatskog | srpski, mađarski, češki, talijanski kao materinski (ITA), latinski, grčki | polazni tekst uz skupinu pitanja, a materinski i pisani rad |

Zajednička mehanika su spremanje i nastavak, sat, predaja i bodovanje na poslužitelju. Dijelove, trajanje, vrste zadataka, bodove i izgled svaki jezik uzima iz svojeg kataloga i nacrta.
