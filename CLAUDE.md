@AGENTS.md

## Manje tokena

Odluka vlasnika od 26. 12. 2026. Vrijedi za sve sesije.

1. **Automatsko sažimanje.** Isti posao nastavlja se u istoj sesiji, a razgovor se sažima sam (`CLAUDE_CODE_AUTO_COMPACT_WINDOW=300000` u postavkama okruženja). Nova sesija otvara se samo za novi zadatak ili neovisnu provjeru. Zbog sažimanja se odluke, brojke i sljedeći korak nakon svake cjeline spremaju na GitHub, u predaju do 20 redaka.
2. **Program prije modela.** Model čita samo ono što program ne može sam potvrditi.
3. **Isječci umjesto cijelih stranica.** Na jednu sliku stavi više zadataka, svaki s ispisanim brojem.
4. **Ništa se ne čita dvaput.** Rezultat čitanja pamti se po otisku PDF-a i stranici. Iznimka je namjerno drugo, slijepo čitanje radi provjere.
5. **Kratak ispis.** U razgovor ide najviše 20 redaka, a puni ispis u datoteku.
6. **Jeftiniji model za jednostavno čitanje.** Haiku se prvo mjeri na 200 poznatih odgovora. Ako točnost nije barem 99,5 %, ostaje Sonnet.
7. **Tablica umjesto JSON-a.** Popise modelu daj kao CSV ili tablicu, samo s potrebnim stupcima. Podaci u bazi ostaju u JSON-u.

Ušteda ne smije smanjiti točnost: nesiguran odgovor ostaje prazan, a „potvrđeno” ne dobiva ono što je pročitano samo jednom.
