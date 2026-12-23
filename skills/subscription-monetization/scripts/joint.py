#!/usr/bin/env python3
"""Run selected local QA audits or reconcile mutually exclusive payment outcomes."""

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from economics import number, ratio, round_decimal
from growth import money_code

SKILLS = {
    "tracking": "tracking-audit",
    "ab": "ab-test-qa",
    "payment": "payment-qa",
    "onboarding": "onboarding-qa",
}
ROOT = Path(__file__).resolve().parents[2]
CODES = {"PASS": 0, "FAIL": 1, "ERROR": 2, "UNKNOWN": 3}


def run_one(name, file):
    """Never include raw events, subprocess output or identifiers in the summary."""
    if file is None:
        return {"status": "UNKNOWN", "reason": "missing_case"}
    runner = ROOT / name / "scripts" / "audit.mjs"
    if not runner.is_file():
        return {"status": "UNKNOWN", "reason": "skill_not_installed"}
    node = shutil.which("node")
    if not node:
        return {"status": "UNKNOWN", "reason": "node_unavailable"}
    if not file.is_file():
        return {"status": "ERROR", "reason": "invalid_case_path"}
    with tempfile.TemporaryDirectory(prefix="joint-qa-") as tmp:
        report = Path(tmp) / "report.json"
        try:
            p = subprocess.run(
                [node, str(runner.resolve()), str(file.resolve()), str(report)],
                cwd=tmp,
                timeout=60,
                stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                check=False,
            )
            if p.returncode not in (0, 1, 3) or not report.is_file():
                return {
                    "status": "ERROR",
                    "reason": "run_native_auditor_for_diagnostics",
                }
            result = json.loads(report.read_text(encoding="utf-8"))
            status = result["status"]
            rows = result["rows"]
            if (
                result["type"] != name
                or status not in ("PASS", "FAIL", "UNKNOWN")
                or CODES[status] != p.returncode
                or not isinstance(rows, list)
            ):
                raise ValueError
            counts = {k: 0 for k in ("PASS", "FAIL", "UNKNOWN")}
            issues = []
            for index, row in enumerate(rows, 1):
                counts[row["status"]] += 1
                if row["status"] != "PASS":
                    issues.append(index)
            if result["totals"] != counts:
                raise ValueError
            if not rows and status == "PASS":
                return {"status": "UNKNOWN", "reason": "no_checks"}
            return {"status": status, "checks": counts, "nonpassing_rows": issues}
        except subprocess.TimeoutExpired:
            return {"status": "ERROR", "reason": "timeout"}
        except (KeyError, ValueError, TypeError, OSError):
            return {"status": "ERROR", "reason": "unexpected_native_report"}


def audit(args):
    selected = set(args.need)
    selected.update(k for k in SKILLS if getattr(args, k) is not None)
    if not selected:
        raise ValueError("provide an audit case or --need")
    results = {
        name: run_one(name, getattr(args, k))
        for k, name in SKILLS.items()
        if k in selected
    }
    states = {v["status"] for v in results.values()}
    worst = next(s for s in ("ERROR", "FAIL", "UNKNOWN", "PASS") if s in states)
    return {
        "declared_scope": args.scope,
        "selected_checks": worst,
        "cross_source_join": "not_checked",
        "revenue_effect": "not_inferred",
        "audits": results,
    }, CODES[worst]


def loss(args):
    n, f, r, p, x, c, u = (number(v, "count", integer=True) for v in args.counts)
    if f > n or r + p + x + c + u != f:
        raise ValueError(
            "failed must be <= attempted and equal recovered + pending + final_failed + canceled + other"
        )
    result = {
        "attempted": int(n),
        "ever_failed": int(f),
        "no_failure": int(n - f),
        "recovered": int(r),
        "pending": int(p),
        "final_failed": int(x),
        "canceled": int(c),
        "other": int(u),
        "ever_failed_pct": ratio(f, n, 100),
        "recovered_of_failed_pct": ratio(r, f, 100),
        "final_failed_per_1000_attempted": ratio(x, n, 1000),
        "scenario": None,
    }
    options = [args.eligible, args.lift_pp, args.margin, args.currency]
    if any(v is not None for v in options):
        if any(v is None for v in options):
            raise ValueError(
                "a scenario needs --eligible, --lift-pp, --margin and --currency"
            )
        e = number(args.eligible, "eligible", integer=True)
        uplift = number(args.lift_pp, "lift_pp")
        margin = number(args.margin, "margin")
        if e > x or uplift > 100:
            raise ValueError(
                "eligible cannot exceed final failures and lift cannot exceed 100 pp"
            )
        extra = e * uplift / 100
        result["scenario"] = {
            "basis": "hypothetical",
            "eligible": int(e),
            "lift_pp": uplift,
            "currency": money_code(args.currency),
            "margin_per_recovery": margin,
            "expected_extra_recoveries": extra,
            "expected_extra_contribution": extra * margin,
        }
    return result, 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    p = sub.add_parser(
        "audit",
        help="summarize independent native cases without uploading observations",
    )
    p.add_argument(
        "--scope",
        required=True,
        choices=["fixture", "local", "dev", "production", "historical"],
    )
    for k, name in SKILLS.items():
        p.add_argument("--" + k, type=Path, metavar="CASE", help=name + " input JSON")
    p.add_argument(
        "--need",
        nargs="+",
        choices=sorted(SKILLS),
        default=[],
        help="also flag missing cases",
    )
    p = sub.add_parser(
        "loss",
        help="attempted, ever failed, recovered, pending, final failed, canceled, other",
    )
    p.add_argument("counts", nargs=7, metavar="COUNT")
    for k in ("eligible", "lift-pp", "margin", "currency"):
        p.add_argument("--" + k)
    args = parser.parse_args()
    try:
        result, code = (audit if args.action == "audit" else loss)(args)
        print(
            json.dumps(
                result,
                ensure_ascii=False,
                indent=2,
                default=lambda d: str(round_decimal(d)),
            )
        )
        return code
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    sys.exit(main())
