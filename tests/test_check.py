import copy
import unittest

from jsonschema import ValidationError
from scripts.check import ROOT, manuscript, read, validate


class Checks(unittest.TestCase):
    def setUp(self):
        self.data = read(ROOT / "tests/fixtures/synthetic.json")
        self.claim = self.data["claim"][0]
        self.src = self.data["source"][0]

    def check(self):
        return validate(self.data, synthetic=True)

    def invalid(self):
        with self.assertRaises(ValueError):
            self.check()

    def test_fixture_quarantined(self):
        self.assertEqual(len(self.check()[0]), 8)
        with self.assertRaises(ValueError):
            validate(self.data)

    def test_duplicate_id(self):
        self.data["person"].append(self.data["person"][0])
        self.invalid()

    def test_unknown_field(self):
        self.src["invented"] = True
        with self.assertRaises(ValidationError):
            self.check()

    def test_dangling(self):
        self.claim["subject"] = "PERSON-404"
        self.invalid()

    def test_dates(self):
        event = self.data["event"][0]
        event.update(start="2002-12", end="2002")
        self.check()
        event["end"] = "2002-11"
        self.invalid()
        event["start"] = "2001-02-29"
        self.invalid()

    def test_office(self):
        self.data["person"][0]["death"] = "1999"
        self.invalid()

    def test_relation(self):
        self.data["relationship"][0].update(start=None, end=None)
        self.invalid()

    def test_abstract(self):
        self.src["access"] = "abstract_read"
        self.invalid()

    def test_locator(self):
        self.claim["evidence"][0]["passage"] = "P2"
        self.invalid()

    def test_verification(self):
        self.claim.update(status="verified", confidence="high", reviewed_by="TEST-A",
                          review_report="synthetic")
        self.invalid()
        self.claim.update(reviewed_by="TEST-B", risks=["wealth"])
        other = copy.deepcopy(self.src)
        other["id"] = "SRC-TEST002"
        self.data["source"].append(other)
        self.claim["source_ids"].append(other["id"])
        self.claim["evidence"].append(dict(source=other["id"], passage="P1"))
        self.invalid()
        other["origin"] = "TEST-B"
        self.check()
        self.claim["controversy"] = True
        self.invalid()

    def test_primary_owner(self):
        self.data["chapter"].append(dict(self.data["chapter"][0], id="CH-TEST002", order=2))
        self.invalid()

    def test_manuscript(self):
        chapter = self.data["chapter"][0]
        triples = self.check()[1]
        body = "模拟。[^a]\n[^a]: 模拟页一 [CLM-TEST001@SRC-TEST001#P1]"
        manuscript(body, chapter, triples)
        for bad in (body + "待核", body.replace("P1", "P2"), body.replace("a]:", "b]:")):
            with self.assertRaises(ValueError):
                manuscript(bad, chapter, triples)
