import unittest

from stanje_rada import ispis_ploce, ploca, zadatak


def z(tijelo, oznake=('ploča', 'stanje: u radu'), state='open', n=1):
    return {'number': n, 'title': 'Predmet: Izmišljeni', 'state': state, 'body': tijelo,
            'labels': [{'name': o} for o in oznake]}


class Ploca(unittest.TestCase):
    def test_ispravan_zadatak(self):
        self.assertEqual(zadatak(z('- [x] Prvi\n- [ ] Drugi'))[2:], ('u radu', 1, 2, 'Drugi', []))

    def test_pokvareni_zadaci(self):
        self.assertEqual(zadatak(z('bez popisa', ('ploča',)))[6], ['nema oznake stanja', 'nema koraka'])
        self.assertEqual(zadatak(z('- [ ] A\n- [x] B'))[6], ['preskočen korak'])
        self.assertEqual(zadatak(z('- [X] A'))[6], ['svi koraci obavljeni, a zadatak otvoren'])
        self.assertEqual(zadatak(z('- [ ] A', state='closed'))[6], ['zatvoren s neobavljenim koracima'])

    def test_ispis_i_tablica(self):
        svi = [z('- [ ] A', ('ploča',), n=i) for i in range(1, 50)]
        self.assertEqual(len(ispis_ploce(svi).splitlines()), 30)
        self.assertEqual(len(ploca(svi)), 5 + 49)


if __name__ == '__main__':
    unittest.main()
