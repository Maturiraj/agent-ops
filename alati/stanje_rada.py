#!/usr/bin/env python3
"""Popiši otvorene PR-ove i grane bez PR-a u svim repozitorijima Maturiraja.

python3 alati/stanje_rada.py   (traži prijavljen gh)
Zapis je u docs/STANJE-RADA.md i ne uređuje se ručno. Privatni repozitoriji navode se samo brojem.
"""
import concurrent.futures, datetime, json, pathlib, subprocess, sys

REPOI = ('app server skripte ispiti sadrzaj podaci ispitna-baza agent-ops ai-profesor ai-agenti racuni pretplate dashboard game kalkulator '
         'prijemni medicinar roditelji plan-ucenja checklist termini atlas formule naslovnica preloader administracija maturiraj-eng-audio').split()


def gh(put):
    r = subprocess.run(['gh', 'api', put], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f'{put}: {r.stderr.strip()}')
    return json.loads(r.stdout)


def sve(put):
    van, n = [], 1
    while True:
        d = gh(f"{put}{'&' if '?' in put else '?'}per_page=100&page={n}")
        van += d
        if len(d) < 100:
            return van
        n += 1


def ispred(b, osnova, sha):
    r = subprocess.run(['gh', 'api', f'{b}/compare/{osnova}...{sha}?per_page=1'], capture_output=True, text=True)
    if r.returncode and 'No common ancestor' in r.stderr:
        return 'odvojena povijest'
    if r.returncode:
        sys.exit(f'{b} {sha}: {r.stderr.strip()}')
    n = json.loads(r.stdout)['ahead_by']
    return n and f'commita ispred: {n}'


def cisto(t):
    return t.replace('|', '/').replace('\n', ' ')


def main():
    redovi, dijelovi, zbroj = [], [], [0, 0, 0]

    def jedan(r):
        b = f'repos/Maturiraj/{r}'
        info = gh(b)
        prs = sve(f'{b}/pulls?state=all')
        otv = [p for p in prs if p['state'] == 'open']
        spojeno = sum(bool(p['merged_at']) for p in prs)
        ima_pr = {p['head']['ref'] for p in otv} | {info['default_branch']}
        bez = []
        for g in sve(f'{b}/branches'):
            if g['name'] in ima_pr:
                continue
            # adresa s SHA radi i kad ime grane sadrži znakove koji smetaju u adresi
            a = ispred(b, info['default_branch'], g['commit']['sha'])
            if a:
                bez.append((g['name'], a, g['commit']['sha'][:7]))
        return info, spojeno, otv, bez

    with concurrent.futures.ThreadPoolExecutor(6) as ex:
        svi = list(ex.map(jedan, REPOI))
    for r, (info, spojeno, otv, bez) in zip(REPOI, svi):
        zbroj = [zbroj[0] + spojeno, zbroj[1] + len(otv), zbroj[2] + len(bez)]
        ime = f"{r} (privatno)" if info['private'] else f"[{r}](https://github.com/Maturiraj/{r})"
        redovi.append(f'| {ime} | {spojeno} | {len(otv)} | {len(bez)} |')
        if info['private'] or not (otv or bez):
            continue
        d = ['', f'## {r}', '']
        if otv:
            d += ['| PR | Naslov | Grana | Zadnja verzija |', '|---|---|---|---|']
            d += [f"| [#{p['number']}]({p['html_url']}) | {cisto(p['title'])} | `{p['head']['ref']}` | {p['head']['sha'][:7]} |" for p in otv]
        if bez:
            d += ['', 'Grane bez otvorenog PR-a, s commitovima kojih nema na glavnoj grani:', '']
            d += [f'- `{n}` ({s}), {a}' for n, a, s in bez]
        dijelovi += d
    dan = datetime.datetime.now(datetime.timezone.utc).strftime('%d. %m. %Y. u %H:%M UTC')
    t = ['# Stanje rada', '', f'Snimka {dan}. Izrađuje je `alati/stanje_rada.py`.', '',
         'Popis služi da se ništa ne izgubi. Nije redoslijed spajanja. Grana ispred glavne može sadržavati i rad koji je već spojen na drugi način, pa se prije brisanja uspoređuje sadržaj.', '',
         '| Repozitorij | Spojeno | Otvoreni PR-ovi | Grane bez PR-a |', '|---|---:|---:|---:|', *redovi,
         f'| **Ukupno** | **{zbroj[0]}** | **{zbroj[1]}** | **{zbroj[2]}** |', *dijelovi, '']
    (pathlib.Path(__file__).resolve().parent.parent / 'docs/STANJE-RADA.md').write_text('\n'.join(t))
    print(*zbroj)


if __name__ == '__main__':
    main()
