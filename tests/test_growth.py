import json
import subprocess
import sys
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import install


class InstalledSkill(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.scripts = install.install(Path(folder.name)) / "scripts"

    def run_cli(self, script, *args, code=0):
        process = subprocess.run(
            [sys.executable, "-B", str(self.scripts / (script + ".py")), *map(str, args)],
            cwd=self.scripts.parent, text=True, capture_output=True,
        )
        self.assertEqual(process.returncode, code, process.stderr)
        return json.loads(process.stdout) if process.stdout else None

    def test_ceiling_and_marginal_cost(self):
        avg = self.run_cli("growth", "feedback", "USD", 35, 1200, 20, 1500, "--target", 1.2)
        extra = self.run_cli("growth", "feedback", "USD", 35, 300, 4, 300, "--target", 1.2)
        self.assertEqual(Decimal(avg["actual_cac"]), 60)
        self.assertEqual(Decimal(avg["max_cac"]), Decimal("62.50"))
        self.assertTrue(avg["meets_target"])
        self.assertFalse(extra["meets_target"])

    def test_zero_payers(self):
        empty = self.run_cli("growth", "feedback", "USD", 35, 250, 0, 0)
        self.assertIsNone(empty["actual_cac"])
        self.assertIsNone(empty["max_cac"])
        self.assertEqual(Decimal(empty["after_spend"]), -250)
        self.run_cli("growth", "feedback", "USD", 35, 250, 0, 100, code=2)

    def test_price_volume(self):
        out = self.run_cli("growth", "offer", 40, 32, "--old-cost", 4, "--new-cost", 4)
        self.assertEqual(Decimal(out["required_relative_change_pct"]), Decimal("28.5714"))
        self.run_cli("growth", "offer", 40, 32, "--old-cost", 4, code=2)

    def test_coverage_and_largest_asset(self):
        group, = self.run_cli("growth", "creative", ROOT / "examples" / "assets.csv")
        self.assertEqual(Decimal(group["tag_coverage_pct"]), Decimal("83.3333"))
        rows = {x["theme"]: x for x in group["themes"]}
        self.assertIsNone(rows["unknown"]["gross24_paired"])
        theme = rows["weekly-report"]
        self.assertEqual(Decimal(theme["gross24_over_paired_spend_pct"]), 54)
        self.assertEqual(Decimal(theme["excluding_largest"]["gross24_over_paired_spend_pct"]), 60)

    def test_market_rates_and_reconciliation(self):
        report = self.run_cli("growth", "market", 200, 80, "--renewal", 160, 72)
        self.assertEqual(Decimal(report["net_renewal"]["pct"]), 45)
        self.assertIsNone(report["recovered_of_failed"])
        self.run_cli("growth", "market", 100, 20, "--recovered", 10, "--pending", 11, code=2)

    def test_loss_scenario(self):
        counts = (200, 80, 15, 30, 20, 10, 5)
        self.assertIsNone(self.run_cli("joint", "loss", *counts)["scenario"])
        out = self.run_cli("joint", "loss", *counts, "--eligible", 12, "--lift-pp", 5,
                           "--margin", 24, "--currency", "USD")
        self.assertEqual(Decimal(out["scenario"]["expected_extra_contribution"]), Decimal("14.4"))
        self.run_cli("joint", "loss", 200, 80, 15, 31, 20, 10, 5, code=2)

    def test_missing_optional_integrations(self):
        out = self.run_cli("joint", "audit", "--scope", "fixture", "--need", "ab",
                           "--payment", "fixture.json", code=3)
        self.assertEqual(out["selected_checks"], "UNKNOWN")
        self.assertEqual(out["audits"]["payment-qa"]["reason"], "skill_not_installed")
        self.assertEqual(out["cross_source_join"], "not_checked")
