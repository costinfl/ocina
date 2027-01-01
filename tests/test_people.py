"""The joins of people, in builders/tables/people.csv."""
import csv, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "builders")]
import people
from holders import split

def who(text): return [people.find(h).get("holder") for h in split(text)["holders"]]
GHICA = "o:pers-grigore-ghica-domn"


class People(unittest.TestCase):
    def test_one_prince_under_two_titles(self):
        for t in ["Măria sa Grigorie vodă Ghica", "domnul Grigore Vodă Ghica", "Grigore Ghica vodă", "cneazul Grigorie Ghica", "cneazul Grigore Ghica"]: self.assertEqual(who(t), [GHICA], t)

    def test_others_are_joined_to_nobody(self):
        for t in ["cneazul Grigorie Șuțu", "cneazul Ioan Caragea", "căminar Alecu Ghica", "Grigore Ghica", "nepoții cneazului Grigore Ghica"]: self.assertNotIn(GHICA, who(t), t)

    def test_name_surname_and_office_must_agree(self):
        self.assertEqual(set(who("banul Grigore Brâncoveanu") + who("biv vel ban Gr. Brâncoveanu")), {"o:pers-grigore-brancoveanu-ban"})
        self.assertEqual(who("cneazul Grigorie Șutul"), who("măria sa beizadea Grigore Șuțu"))                  # the owner's decision
        self.assertNotEqual(who("medelnicerul Dimitrache Urianu"), who("pitarul Dumitrache Urianu"))      # two offices: not joined
        self.assertEqual(who("clucereasa Zmaranda Otetelișanca"), ["o:pers-zmaranda-otetelisanca-clucereasa"])
        for t in ["cneazul Ipsilant", "vornicul Știrbei"]: self.assertEqual(who(t), [None], t)

    def test_a_doubtful_join_says_so(self):
        [h] = split("paharnicul Gheorghe Boldescu")["holders"]
        self.assertEqual(people.find(h), {"holder": "o:pers-gheorghe-boldescu-paharnic", "unsure": ["holder"]})
        for a, b in ("casa răp.paharnic Petrache Gorneanu", "casa paharnicului Petrache Gorneanu"), ("biv vel vistier Ștefan Zătreanu", "vtori vistier Ștefan Zătreanu"): self.assertEqual(who(a), who(b)); self.assertNotEqual(who(a), [None])

    def test_the_ghicas_are_told_apart(self):
        ids = [who(t)[0] for t in ("vornic Alexandru Scarlat Ghica", "dvornicul Alexandru Ghica", "dvornicul Alecu Ghica", "căminar Alecu Ghica", "dvornicul Nicolae Ghica", "cocoana Profirita Ghica", "hatman Tache Ghica")]
        self.assertEqual(len(set(ids) - {None}), 7)
        for a, b in ("dvornicul Alexandru Scarlat Gliica", 0), ("vel spătar Alexandru Ghica", 2), ("vel spătar Alecu Ghica", 2), ("hatmanul Dumitrache Scarlat Ghica", 6): self.assertEqual(who(a), [ids[b]], a)

    def test_one_form_can_be_doubtful(self):
        for t, other, sure in ("biv vel logofăt Văcărescu", "logofăt Iancu Văcărescu", False), ("banul Văcărescu", "banul Barbu Văcărescu", False), ("Măria sa Dumitrache Moruz", "beizadea Dumitrache Moruzu", True):
            [a], [b] = split(t)["holders"], split(other)["holders"]
            self.assertEqual(people.find(a), {**people.find(b), **({} if sure else {"unsure": ["holder"]})}, t); self.assertNotIn("unsure", people.find(b))
        self.assertEqual(people.find(split("cocoana Elenca Caragea")["holders"][0]), {"holder": "o:pers-elenca-caragea"})
        for t in ["Văcărescu", "vornicul Văcărescu", "banul Ghica", "cocoana Elenca Bărcăneasca", "maior Grigore Caribolu", "medelnicerul Costache Lipănescu"]: self.assertEqual(who(t), [None], t)

    def test_a_surname_that_stands_once_for_several(self):
        self.assertEqual(who("Grigore, Costache și Alecu Lipăneștii"), [None, "o:pers-costache-lipanescu", None])
        self.assertEqual({who(t)[0] for t in ("cocoana Cleopatra", "prințeasa Cleopatra", "prințipesa Cleopatra")}, {"o:pers-cleopatra-principesa"})

    def test_the_filipescus_are_told_apart(self):
        ids = {t: who(t + " Filipescu") for t in ("vornicul Grigorie", "aga Grigorie", "logofătul Alexandru", "căminarul Alexandru", "hatman Mihăiță", "hatman Nicolae", "vornic Iordache", "căminarul Iancu")}
        self.assertEqual(len({i for [i] in ids.values()} - {None}), 8)
        for t, same, sure in (("hatman Mihaiu", "hatman Mihăiță", True), ("hatman Necolae", "hatman Nicolae", True), ("Mihai", "hatman Mihăiță", False), ("vornicul Mihăiță", "hatman Mihăiță", False), ("aga Nicolae", "hatman Nicolae", False),
                              ("vornicul Alexandru", "logofătul Alexandru", False), ("căminar Alecu", "căminarul Alexandru", False)):
            [h] = split(t + " Filipescu")["holders"]
            self.assertEqual(people.find(h), {"holder": ids[same][0], **({} if sure else {"unsure": ["holder"]})}, t)
        for t in ("polcovnicul Filipescu", "stolniceasa Elenca Filipeasca", "cocoana Elenca Filipeasca", "paharnicul Mihai Filipescu", "popa Mihai Filipescu"): self.assertEqual(who(t), [None], t)

    def test_ralea_and_balaceanu(self):
        self.assertEqual([people.find(split(t)["holders"][0]) for t in ("dvornicul Grigore Ralea", "vel hatman Costache Bălăceanu")], [{"holder": "o:pers-grigore-ralea-vornic"}, {"holder": "o:pers-costache-balaceanu-hatman"}])
        self.assertEqual(people.find(split("biv vel vornic Ralea")["holders"][0]), {"holder": "o:pers-grigore-ralea-vornic", "unsure": ["holder"]})
        for t in ("vtori vistier Ralea", "pitarul Costache Bălăceanu"): self.assertEqual(who(t), [None], t)

    def test_the_list_of_1829_settles_some(self):
        for a, b, sure in (("căminarul Ștefan Moshu", "căminar Ștefan Hagi Moscu", True), ("vornicul Dimitrie Bibescu", "vornicul Dimitrache Bibescu", True), ("vel vistier Alexandru Vilara", "biv vel hatman Alex. Vilara", True), ("stolnicul lacovache Prijbeanu (!)", "stolnicul Iacovache Prijbeanu", True),
                           ("medelnicer Ienuță Crăciunescu", "medelnicerul Enuță Crăciunescu", True), ("clucerul Alexandru Vlangari", "clucer Alexandru Vlangali", True), ("stolnicul Grigorie Drugănescu", "paharnicul Grigorie Drugănescu", False), ("vornic Costache Câmpineanu", "vornic Costandin Câmpineanu", False)):
            [x], [y] = split(a)["holders"], split(b)["holders"]
            self.assertIn("holder", people.find(y), b); self.assertEqual(people.find(x), {**people.find(y), **({} if sure else {"unsure": ["holder"]})}, a)
        for a, b in ("stolnicul Costache Neculescu", "slugerul Costache Neculescu"), ("medelnicerul Dimitrache Urianu", "pitarul Dumitrache Urianu"), ("slugerul Ioan Sâmboteanu", "slugerul Iancu Sâmboteanu"): self.assertNotEqual(who(a), who(b))

    def test_a_name_that_leaves_something_out(self):
        for a, b, sure in (("banul Brâncoveanu", "banul Grigore Brâncoveanu", True), ("banu Bălăceanu", "banul Costandin Bălăceanu", False), ("casa domnului Ipsilant", "domnul Costandin Ipsilant", False), ("casa răp. Marin Butculescu", "serdar Marin Butculescu", True),
                           ("Barbu Știrbei", "vornicul Barbu Știrbei", False), ("d-ei Elenca Crețuleasca", "păhărniceasa Elenca Crețuleasca", False)):
            [x], [y] = split(a)["holders"], split(b)["holders"]
            self.assertIn("holder", people.find(y), b); self.assertEqual(people.find(x), {**people.find(y), **({} if sure else {"unsure": ["holder"]})}, a)

    def test_a_form_can_hold_for_one_county(self):
        [h] = split("Mihalache Măriuțeanu")["holders"]
        self.assertEqual(people.find(h, "h:plasa-pitestilor-arges"), {"holder": "o:pers-mihalache-mariuteanu-logofat", "unsure": ["holder"]})
        for d in "", "h:plasa-mostistea-ilfov": self.assertEqual(people.find(h, d), {})

    def test_a_form_can_hold_for_one_plasa(self):
        [h] = split("Costache Pâcleanu")["holders"]; p = "o:pers-costache-pacleanu"
        self.assertEqual(people.find(h, "h:plasa-parscovului-buzau"), {"holder": p}); self.assertEqual(people.find(h, "h:plasa-saratii-buzau"), {"holder": p, "unsure": ["holder"]})
        for d in "", "h:plasa-slanic-buzau": self.assertEqual(people.find(h, d), {})

    def test_the_father_can_tell_who_it_is(self):
        f = "o:pers-hristodor-filitis"
        for t in "Hristodor Filitis sin serdar Iamandi", "Hristodor sin serdar Iamandi Filitis", "Hristodor sin serdar Iamandi Filiti": self.assertEqual(who(t), [f], t)
        self.assertEqual(who("Hristodor sin serdar Iamandi"), [None])
        self.assertEqual(people.find(split("Hristodor Filiti")["holders"][0]), {"holder": f, "unsure": ["holder"]})

    def test_the_husband_can_tell_who_it_is(self):
        self.assertEqual(who("Zmaranda soția răp. Costandin Periețeanu"), ["o:pers-zmaranda-perieteanu"]); self.assertEqual(who("Zmaranda"), [None])

    def test_a_misprint(self): self.assertEqual(who("serdarul Gavriil Modreanu"), who("serdarul Gavriil Codreanu"))

    def test_the_table(self):
        used = {people.find(h, r["district"]).get("holder") for r in csv.DictReader((ROOT / "data/1831/holdings.csv").read_text(encoding="utf-8").splitlines()) for h in split(r["owner_as_printed"])["holders"]}
        self.assertEqual({r["id"] for r in people.ROWS}, used - {None})
        was = [i for r in people.ROWS for i in r["was"].split("|") if i]
        self.assertFalse(set(was) & {r["id"] for r in people.ROWS})                       # an id is never used again
        for r in people.ROWS: self.assertTrue(r["id"].startswith("o:pers-") and r["name"] and r["note"], r)


    def test_relations(self):
        ids, pairs = {r["id"] for r in people.ROWS}, [frozenset((k["person"], k["of"])) for k in people.KIN]
        self.assertEqual(len(pairs), len(set(pairs)))
        for k in people.KIN: self.assertTrue({k["person"], k["of"]} <= ids and k["person"] != k["of"] and k["reason"] and k["page"] and k["is"] in ("brother", "nephew", "brotherInLaw"), k)


if __name__ == "__main__": unittest.main()
