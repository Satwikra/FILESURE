import unittest

from app import app
from checker.validation import validate_batch


def row(text):
    return validate_batch(text, year=2026)["results"][0]


class Formats(unittest.TestCase):
    def test_example(self):
        result = row("L17110MH1973PLC019786")
        self.assertTrue(result["valid"])
        self.assertEqual(
            result["data"],
            {
                "entity": "Company",
                "listing": "Listed",
                "state": "Maharashtra",
                "year": 1973,
                "companyType": "Public limited company",
                "industryCode": "17110",
                "registrationNumber": "019786",
            },
        )

    def test_records(self):
        records = {
            "U74999RJ1857PLC000649": ("Rajasthan", 1857),
            "L29120TZ1960PLC000351": ("Tamil Nadu", 1960),
            "L65993PN2007PLC130076": ("Maharashtra", 2007),
            "U40108CT2003SGC015822": ("Chhattisgarh", 2003),
            "U65923UR1922PLC000234": ("Uttarakhand", 1922),
            "U74999LH2021GOI011282": ("Ladakh", 2021),
        }
        for number, expected in records.items():
            with self.subTest(number=number):
                d = row(number)["data"]
                self.assertEqual((d["state"], d["year"]), expected)

    def test_unlisted_public(self):
        d = row("U00000TZ1994PLC005659")["data"]
        self.assertEqual(d["listing"], "Unlisted")
        self.assertEqual(d["companyType"], "Public limited company")
        self.assertEqual(d["industryCode"], "00000")

    def test_types(self):
        for code, label in {
            "GOI": "Central government",
            "SGC": "State government",
            "NPL": "Non-profit",
            "PTC": "Private limited",
            "OPC": "One person",
            "FLC": "Foreign-owned public",
            "FTC": "Foreign-owned private",
            "GAP": "Guarantee",
            "GAT": "Guarantee",
            "ULT": "Private unlimited",
            "ULL": "Public unlimited",
        }.items():
            with self.subTest(code=code):
                self.assertTrue(
                    row("U00001DL2020" + code + "000001")["data"]["companyType"].startswith(label)
                )

    def test_llp(self):
        for number in ["AAA-1234", "LLP-0001", "uaa-0091", "  aaa-0025  "]:
            with self.subTest(number=number):
                r = row(number)
                self.assertTrue(r["valid"])
                self.assertEqual(r["kind"], "LLPIN")
                self.assertEqual(r["data"]["entity"], "LLP")
                for key in ["listing", "state", "year"]:
                    self.assertIsNone(r["data"][key])

    def test_specific_diagnostics(self):
        for number, code in {
            "X17110MH1973PLC019786": "LISTING",
            "U1711QMH1973PLC019786": "INDUSTRY",
            "L17110ZZ1973PLC019786": "STATE",
            "L17110M01973PLC019786": "STATE_FORMAT",
            "L17110MH0000PLC019786": "YEAR",
            "L17110MH2027PLC019786": "FUTURE",
            "L17110MH19A3PLC019786": "YEAR_FORMAT",
            "L17110MH1973XYZ019786": "TYPE",
            "L17110MH1973PL8019786": "TYPE_FORMAT",
            "L17110MH1973PLC01978A": "REGISTRATION",
            "L17110MH1973PLC01978": "CIN_LENGTH",
            "ABC-12O4": "SUFFIX",
            "123-4567": "PREFIX",
            "aaa1234": "SEPARATOR",
            "AAA@1234": "SEPARATOR",
            "AAA-123": "SUFFIX_LENGTH",
            "AAA-12345": "SUFFIX_LENGTH",
            "AB-1234": "PREFIX_LENGTH",
            "ABC-１２３４": "SUFFIX",
            "ßA-1234": "PREFIX_LENGTH",
            "ABC -1234": "SPACE",
            "AAA-1234,BBB-1234": "MULTIPLE",
            "hello": "UNKNOWN",
            "x" * 1000: "LONG",
        }.items():
            with self.subTest(number=number):
                r = row(number)
                self.assertFalse(r["valid"])
                self.assertEqual(r["errors"][0]["code"], code)
                self.assertIsNone(r["data"])

    def test_positions(self):
        self.assertEqual(row("ABC-12O4")["errors"][0]["start"], 7)
        errors = row("X17110ZZ1973PLC01978A")["errors"]
        self.assertEqual([e["start"] for e in errors], [1, 7, 21])

    def test_year_boundary(self):
        self.assertTrue(row("U00001KA2026OPC000001")["valid"])
        self.assertFalse(row("U00001KA2027OPC000001")["valid"])

    def test_whitespace(self):
        self.assertEqual(validate_batch(" \n\t\r\n")["results"], [])

    def test_batch(self):
        r = validate_batch("\r\n aaa-1234 \r\n\r\nAAA-1234\nfoo", offset=500)
        self.assertEqual([v["line"] for v in r["results"]], [502, 504, 505])
        self.assertEqual(r["summary"], {"total": 3, "valid": 2, "invalid": 1})

    def test_large(self):
        result = validate_batch("AAA-1234\n" * 9999 + "ABC-12O4")
        self.assertEqual(result["summary"], {"total": 10000, "valid": 9999, "invalid": 1})
        self.assertEqual(result["results"][-1]["line"], 10000)


class Http(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_web_assets(self):
        with self.client.get("/") as r:
            self.assertEqual(r.status_code, 200)
            page = r.get_data(as_text=True)
            self.assertEqual(page.count("<video autoplay muted loop playsinline"), 3)
            self.assertEqual(page.count("<filter id="), 2)
            self.assertEqual(page.count("data:font/woff2"), 2)
            self.assertIn('id="checker"', page)
        self.assertEqual(self.client.get("/api/health").json, {"status": "ok"})

    def test_invalid_body(self):
        for payload in [{}, [], {"input": None}, {"input": 1}, {"input": "ok", "offset": -1}]:
            self.assertEqual(self.client.post("/api/validate", json=payload).status_code, 400)
        self.assertEqual(
            self.client.post(
                "/api/validate", data="{", content_type="application/json"
            ).status_code,
            400,
        )

    def test_mixed(self):
        r = self.client.post("/api/validate", json={"input": "AAA-1234\nABC-12O4"})
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json["summary"]["invalid"], 1)
        self.assertEqual(r.headers["Cache-Control"], "no-store")

    def test_limits(self):
        for text in ["x" * 270000, "x\n" * 500 + "z"]:
            self.assertEqual(
                self.client.post("/api/validate", json={"input": text}).status_code, 413
            )
        self.assertEqual(
            self.client.post("/api/validate", json={"input": "\n".join(["x"] * 500)}).status_code,
            200,
        )
