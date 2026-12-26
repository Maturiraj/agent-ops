@AGENTS.md

## Manje tokena

Odluka vlasnika od 26. 12. 2026. Vrijedi za sve sesije.

1. **Kraći razgovori.** Nakon oko 200 000 tokena, na kraju tekućeg koraka, sesija piše predaju do 20 redaka, a posao nastavlja nova.
2. **Program prije modela.** Model čita samo ono što program ne može sam potvrditi.
3. **Isječci umjesto cijelih stranica.** Na jednu sliku stavi više zadataka, svaki s ispisanim brojem.
4. **Ništa se ne čita dvaput.** Rezultat čitanja pamti se po otisku PDF-a i stranici. Iznimka je namjerno drugo, slijepo čitanje radi provjere.
5. **Kratak ispis.** U razgovor ide najviše 20 redaka, a puni ispis u datoteku.
6. **Jeftiniji model za jednostavno čitanje.** Haiku se prvo mjeri na 200 poznatih odgovora. Ako točnost nije barem 99,5 %, ostaje Sonnet.
7. **Tablica umjesto JSON-a.** Popise modelu daj kao CSV ili tablicu, samo s potrebnim stupcima. Podaci u bazi ostaju u JSON-u.

Ušteda ne smije smanjiti točnost: nesiguran odgovor ostaje prazan, a „potvrđeno” ne dobiva ono što je pročitano samo jednom.
