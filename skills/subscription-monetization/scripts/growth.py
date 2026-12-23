#!/usr/bin/env python3
"""Offline subscription analysis from aggregated inputs. Python 3.9+."""

import argparse
import csv
import json
import sys
from collections import defaultdict
from decimal import Decimal, InvalidOperation

from economics import number, ratio, round_decimal

D = Decimal


def money_code(value):
    if (
        len(value) != 3
        or not value.isalpha()
        or not value.isascii()
        or not value.isupper()
    ):
        raise ValueError("expected an uppercase three-letter currency")
    return value


def rate(success, n):
    if success > n:
        raise ValueError("count exceeds denominator")
    ci = None
    if n:
        p = success / n
        z = D("1.959964")
        q = 1 + z * z / n
        center = (p + z * z / (2 * n)) / q
        radius = z * ((p * (1 - p) + z * z / (4 * n)) / n).sqrt() / q
        ci = [max(D(0), center - radius) * 100, min(D(1), center + radius) * 100]
    return {
        "count": int(success),
        "denominator": int(n),
        "pct": ratio(success, n, 100),
        "wilson95_pct": ci,
    }


def market(a):
    def count(v):
        return number(v, "users", integer=True) if v is not None else None

    n, f, r, w, i = map(
        count, [a.attempts, a.failed, a.recovered, a.pending, a.insufficient]
    )
    if (r or 0) + (w or 0) > f:
        raise ValueError("recovered + pending exceeds ever failed")
    return {
        "ever_failed": rate(f, n),
        "recovered_of_failed": None if r is None else rate(r, f),
        "pending_of_failed": None if w is None else rate(w, f),
        "insufficient_of_failed": None if i is None else rate(i, f),
        "net_renewal": rate(count(a.renewal[1]), count(a.renewal[0]))
        if a.renewal
        else None,
    }


def offer(a):
    if (a.old_cost is None) != (a.new_cost is None):
        raise ValueError("supply both unit costs or neither")
    old = number(a.old, "old", positive=True) - number(a.old_cost or "0", "old cost")
    new = number(a.new, "new") - number(a.new_cost or "0", "new cost")
    if old <= 0:
        raise ValueError("reference unit value must be positive")
    return {
        "basis": "gross" if a.old_cost is None else "contribution",
        "old_unit": old,
        "new_unit": new,
        "can_match_with_positive_sales": new > 0,
        "required_relative_change_pct": (old / new - 1) * 100 if new > 0 else None,
    }


def feedback(a):
    n = number(a.payers, "payers", integer=True)
    spend = number(a.spend, "spend")
    value = D(a.contribution)
    if not value.is_finite() or abs(value) > D("1e18") or (not n and value > 0):
        raise ValueError("invalid total contribution for cohort")
    target = number(a.target, "target", positive=True)
    return {
        "currency": money_code(a.currency),
        "days": int(number(a.days, "days", True, True)),
        "target_multiple": target,
        "actual_cac": ratio(spend, n),
        "contribution_per_payer": ratio(value, n),
        "max_cac": ratio(max(value, 0), n * target),
        "contribution_over_spend": ratio(value, spend),
        "after_spend": value - spend,
        "meets_target": (value >= spend * target) if spend else None,
    }


def summary(rows):
    spend = sum((x[1] for x in rows), D(0))
    payers = sum(x[2] for x in rows)
    good = [x for x in rows if x[3] is not None]
    cost = sum((x[1] for x in good), D(0))
    gross = sum((x[3] for x in good), D(0)) if good else None
    return {
        "assets": len(rows),
        "spend": spend,
        "payers": int(payers),
        "spend_per_attributed_payer": ratio(spend, payers),
        "paired_spend": cost,
        "paired_spend_pct": ratio(cost, spend, 100),
        "gross24_paired": gross,
        "gross24_over_paired_spend_pct": ratio(gross, cost, 100),
    }


def creative(data):
    reader = csv.DictReader(data)
    fields = [
        "asset",
        "market",
        "kind",
        "language",
        "theme",
        "currency",
        "spend",
        "payers",
        "gross24",
    ]
    if sorted(reader.fieldnames or []) != sorted(fields):
        raise ValueError("expected fields " + ",".join(fields))
    seen, strata = set(), defaultdict(lambda: defaultdict(list))
    media = defaultdict(lambda: [D(0), D(0)])
    for raw in reader:
        if None in raw or None in raw.values():
            raise ValueError("incomplete or extra columns")
        r = {k: v.strip() for k, v in raw.items()}
        if any(not r[k] for k in ("asset", "market", "kind", "language", "currency")):
            raise ValueError("missing identifier or segment")
        if r["asset"] in seen:
            raise ValueError("duplicate allocation key " + r["asset"])
        seen.add(r["asset"])
        group = r["market"], r["kind"], r["language"], money_code(r["currency"])
        tag = r["theme"] or "unknown"
        if tag.lower() in ("unknown", "conflict"):
            tag = tag.lower()
        gross = number(r["gross24"], "gross24") if r["gross24"] else None
        payers = number(r["payers"], "payers", True)
        if not payers and gross:
            raise ValueError("positive receipts without payers")
        spend = number(r["spend"], "spend")
        strata[group][tag].append((r["asset"], spend, payers, gross))
        totals = media[group[0], group[1], group[3]]
        totals[0] += spend
        if tag not in ("unknown", "conflict"):
            totals[1] += spend
    if not seen:
        raise ValueError("empty input")
    result = []
    for key, tags in sorted(strata.items()):
        total = sum(x[1] for rows in tags.values() for x in rows)
        bad = sum(
            x[1]
            for tag, rows in tags.items()
            if tag in ("unknown", "conflict")
            for x in rows
        )
        report = dict(zip(("market", "kind", "language", "currency"), key))
        media_spend, tagged = media[key[0], key[1], key[3]]
        report.update(
            spend=total,
            media_tag_coverage_pct=ratio(tagged, media_spend, 100),
            tag_coverage_pct=ratio(total - bad, total, 100),
            themes=[],
        )
        for tag, rows in sorted(tags.items()):
            rows.sort(key=lambda x: (-x[1], x[0]))
            v = summary(rows)
            v.update(
                theme=tag,
                largest_spend_pct=ratio(rows[0][1], v["spend"], 100),
                excluding_largest=summary(rows[1:]),
            )
            report["themes"].append(v)
        result.append(report)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="mode", required=True)
    p = sub.add_parser("market", help="ever-failed and renewal rates")
    p.add_argument("attempts")
    p.add_argument("failed")
    for key in ["recovered", "pending", "insufficient"]:
        p.add_argument("--" + key)
    p.add_argument("--renewal", nargs=2, metavar=("ELIGIBLE", "NET_RENEWED"))
    p = sub.add_parser("offer", help="break-even change in units sold")
    for key in ["old", "new", "--old-cost", "--new-cost"]:
        p.add_argument(key)
    p = sub.add_parser("feedback", help="same-cohort contribution before advertising")
    for key in ["currency", "days", "spend", "payers", "contribution"]:
        p.add_argument(key)
    p.add_argument("--target", default="1")
    p = sub.add_parser("creative", help="one row per unique asset allocation")
    p.add_argument("csv")
    args = parser.parse_args()
    try:
        if args.mode == "creative":
            if args.csv == "-":
                result = creative(sys.stdin)
            else:
                with open(args.csv, encoding="utf-8-sig", newline="") as stream:
                    result = creative(stream)
        else:
            result = {"offer": offer, "feedback": feedback, "market": market}[
                args.mode
            ](args)
        print(
            json.dumps(
                result,
                ensure_ascii=False,
                indent=2,
                default=lambda d: str(round_decimal(d)),
            )
        )
    except (ValueError, InvalidOperation, OSError, csv.Error) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
