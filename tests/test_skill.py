import csv
import io
import sys
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import install
sys.path.insert(0, str(install.SOURCE / "scripts"))
import economics as e


def row(arm="A", **values):
    record = dict(arm=arm, days=35, currency="USD", assigned=1000, payers=40,
                  initial=800, addons=300, upgrades=0, renewals=400, refunds=50,
                  chargebacks=10, fees=40, delivery=100, ad_spend="")
    record.update(values)
    return record


def report(*records):
    handle = io.StringIO()
    writer = csv.DictWriter(handle, fieldnames=e.FIELDS)
    writer.writeheader()
    writer.writerows(records)
    handle.seek(0)
    return e.compare(handle)


class Metrics(unittest.TestCase):
    def test_switch_loss(self):
        result = e.switching(100, 30, 40, 80)
        self.assertEqual(result["break_even_displaced"], Decimal("37.5"))
        self.assertEqual(result["change"], -200)

    def test_recovery_threshold(self):
        self.assertEqual(e.recovery(20, 40, 35, 20)["change"], -100)
        self.assertEqual(e.recovery(20, 40, 40, 20)["change"], 0)

    def test_unequal_sizes_and_ad_cost(self):
        result = report(row(), row("B", assigned=1200, payers=60, initial=960,
                                   addons=420, renewals=420, refunds=120,
                                   chargebacks=0, fees=60, delivery=180))
        self.assertEqual(result["B_minus_A"]["payer_pct"], 1)
        self.assertEqual(result["B_minus_A"]["contribution_per_1000"], -100)
        self.assertIsNone(result["B_minus_A"]["cac"])
        self.assertIsNone(result["B"]["after_ads_per_1000"])

    def test_refunds_and_fees_once(self):
        a = report(row(ad_spend=1000), row("B"))["A"]
        self.assertEqual(a["cac"], 25)
        self.assertEqual(a["contribution_per_payer"], Decimal("32.5"))
        self.assertEqual(a["after_ads_per_1000"], 300)

    def test_null_not_zero(self):
        delta = report(row(), row("B", fees=""))["B_minus_A"]
        self.assertIsNone(delta["contribution_per_1000"])
        self.assertEqual(delta["gross_per_1000"], 0)

    def test_zero_buyers(self):
        b = report(row(), row("B", payers=0, initial=0, addons=0, renewals=0,
                              refunds=0, chargebacks=0, fees=0, delivery=0, ad_spend=150))["B"]
        self.assertIsNone(b["cac"])
        self.assertEqual(b["after_ads_per_1000"], -150)

    def test_non_comparable(self):
        for other in (row("B", days=90), row("B", currency="EUR"), row("A")):
            with self.assertRaises(ValueError):
                report(row(), other)

    def test_invalid_input(self):
        for change in (dict(payers=1001),dict(assigned=0),dict(payers=1.5),
                       dict(ad_spend=-1),dict(payers=0),dict(fees="NaN"),dict(initial="inf")):
            with self.assertRaises(ValueError):
                report(row(), row("B", **change))

    def test_reject_double_count_column(self):
        with self.assertRaises(ValueError):
            e.compare(io.StringIO(",".join(e.FIELDS) + ",retry\n"))


class Packaging(unittest.TestCase):
    def test_install_and_protect_local_edits(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            with self.assertRaises(ValueError):
                install.install(root, True)
            dst = install.install(root)
            self.assertEqual(install.install(root), dst)
            self.assertEqual(install.install(root, True), dst)
            local = dst / "SKILL.md"
            local.write_text("edited")
            with self.assertRaises(ValueError):
                install.install(root)
            self.assertEqual(local.read_text(), "edited")

    def test_skill_references(self):
        with tempfile.TemporaryDirectory() as folder:
            dst = install.install(Path(folder))
            files = {f.relative_to(install.SOURCE).as_posix() for f in install.SOURCE.rglob("*")
                     if f.is_file() and "__pycache__" not in f.parts}
            self.assertEqual(files, set(install.FILES))
            self.assertTrue((dst / "scripts/economics.py").is_file())


if __name__ == "__main__":
    unittest.main()
