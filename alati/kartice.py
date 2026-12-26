#!/usr/bin/env python3
"""Izradi kartice predmeta iz repozitorija podaci (susjedna mapa).

python3 alati/kartice.py [--podaci ../podaci] [--ref origin/feat/rokovi-2027]
Vlastiti dio predmeta je u alati/posebno.json. Kartice se ne uređuju ručno.
"""
import argparse, collections, csv, io, json, pathlib, re, subprocess

GRUPE = [('HRV', 'Hrvatski'), ('MAT', 'Matematika'), ('ENG', 'Engleski'), ('FIZ', 'Fizika'), ('KEM', 'Kemija'), ('BIO', 'Biologija'),
         ('INF', 'Informatika'), ('LOG', 'Logika'), ('SOC', 'Sociologija'), ('PSI', 'Psihologija'), ('POV', 'Povijest'), ('GEO', 'Geografija'),
         ('PIG', 'Politika i gospodarstvo'), ('ETI', 'Etika'), ('FIL', 'Filozofija'), ('VJE', 'Vjeronauk'), ('LIU', 'Likovna umjetnost'),
         ('GLU', 'Glazbena umjetnost'), ('NJEM', 'Njemački'), ('TAL', 'Talijanski'), ('SPA', 'Španjolski'), ('FRA', 'Francuski'),
         ('LAT', 'Latinski'), ('GRK', 'Grčki'), ('SRP', 'Srpski'), ('CES', 'Češki'), ('MAG', 'Mađarski'), ('ITA', 'Talijanski kao materinski')]


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--podaci', default='../podaci')
    p.add_argument('--ref', default='origin/feat/rokovi-2027')
    a = p.parse_args()
    korijen = pathlib.Path(__file__).resolve().parent.parent

    def git(*x):
        return subprocess.run(['git', '-C', a.podaci, *x], check=True, capture_output=True, text=True).stdout

    def tablica(put):
        return list(csv.DictReader(io.StringIO(git('show', f'{a.ref}:{put}').lstrip('\ufeff'))))

    sha = git('rev-parse', '--short', a.ref).strip()
    planovi = {r['Plan']: r for r in tablica('analiza/Predmeti.csv')}
    zapisi, ostalo = collections.Counter(), collections.Counter()
    for r in tablica('rokovi-obradeni/Status-sastavnica.csv'):
        zapisi[r['Plan']] += int(r['Zapisa'] or 0)
        ostalo[r['Plan']] += int(r['Preostalo'] or 0)
    # Hrvatski se vodi po čestici izvan te tablice, pa se broj uzima iz NAPREDAK.md. Isti izvor provjerava ostale.
    for red in git('show', f'{a.ref}:NAPREDAK.md').splitlines():
        m = re.match(r'\| \[[^]]+\]\(predmeti/([A-Z-]+)\.md\) \|[^|]*· \[(\d+)/(\d+)', red)
        if not m:
            continue
        x, gotovo, ukupno = m[1], int(m[2]), int(m[3])
        if x not in zapisi:
            zapisi[x], ostalo[x] = ukupno, ukupno - gotovo
        elif (zapisi[x], zapisi[x] - ostalo[x]) != (ukupno, gotovo):
            raise SystemExit(f'{x}: NAPREDAK.md i Status-sastavnica.csv se ne slažu')
    if set(zapisi) != set(planovi):
        raise SystemExit(f'Nema broja zapisa: {sorted(set(planovi) ^ set(zapisi))}')
    posebno = json.loads((korijen / 'alati/posebno.json').read_text())
    if set(posebno) != {k for k, _ in GRUPE}:
        raise SystemExit('posebno.json i popis predmeta se ne slažu')
    web = 'https://github.com/Maturiraj/podaci/blob/feat/rokovi-2027'
    popis, broj = [], 0
    for kod, naziv in GRUPE:
        moji = [x for x in planovi if x == kod or x.startswith(kod + '-')]
        if not moji:
            raise SystemExit(f'Nema plana za {kod}')
        broj += len(moji)
        o = [f'# {naziv}', '', f'[Workflow](../docs/WORKFLOW.md) · [Zajednički temelj](../docs/ZAJEDNICKI-TEMELJ.md) · [Svi predmeti](README.md)', '',
             '| Razina | Prvi rok | Drugi rok | Stavke | Poglavlja u planu | Pregledani zapisi zadataka |', '|---|---|---|---:|---:|---|']
        model = ''
        for x in moji:
            t = git('show', f'{a.ref}:predmeti/{x}.md')
            rok = re.search(r'Prvi rok ([^·\n]+?)(?: ·|\*\*|\n).*?Drugi rok ([^·\n]+)', t)
            if not rok:
                raise SystemExit(f'Nema datuma ispita: {x}')
            dio = t.split('## Službeni okvir', 1)[1].split('## Redoslijed', 1)[0]
            model = '## ' + dio.split('## ', 1)[1].strip()
            z = zapisi[x]
            o.append(f"| [{x}]({web}/predmeti/{x}.md) | {rok[1].strip()} | {rok[2].strip()} | {planovi[x]['Stavke s dodatcima']} | {planovi[x]['Poglavlja']} | {z - ostalo[x]} od {z} |")
        red = model.split('\n', 1)
        q = posebno[kod]
        o += ['', f"## Način rada: {red[0][3:]}", '', red[1].strip(), '', '## Posebni koraci', '',
              f"1. **Podaci:** {q['podaci']}", f"2. **Skripta:** {q['skripta']}", f"3. **Ispit:** {q['ispit']}", f"4. **Provjera:** {q['provjera']}",
              '', '## Stanje', '', q['stanje'], '', f'_Izrađeno skriptom `alati/kartice.py` iz `podaci` {sha}. Prijedlog do odobrenja nacrta._', '']
        (korijen / f'predmeti/{kod}.md').write_text('\n'.join(o))
        n = sum(zapisi[x] for x in moji)
        popis.append(f"| [{naziv}]({kod}.md) | {len(moji)} | {n - sum(ostalo[x] for x in moji)} od {n} | {red[0][3:]} | {q['stanje']} |")
    (korijen / 'predmeti/README.md').write_text('\n'.join(['# Predmeti', '', f'{len(GRUPE)} predmeta, {broj} planova s razinama. Svaki prolazi isti [workflow](../docs/WORKFLOW.md), ali s vlastitim sadržajem koraka.', '',
        '„Pregledano” znači da je zapis zadatka iz prošlih rokova uspoređen s knjižicom, ključem i katalogom. Radili su modeli, ne nastavnici. Broj poglavlja na karticama je urednički prijedlog, osim gdje postoji odluka vlasnika.', '',
        '| Predmet | Razine | Pregledano | Način rada | Stanje |', '|---|---:|---|---|---|', *popis, '', f'_Izrađeno skriptom `alati/kartice.py` iz `podaci` {sha}._', '']))
    print(len(GRUPE), 'predmeta,', broj, 'planova')


if __name__ == '__main__':
    main()
