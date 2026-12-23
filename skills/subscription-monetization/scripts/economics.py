#!/usr/bin/env python3
"""Offline, aggregate-only subscription experiment calculations. Python 3.9+."""
import argparse
import csv
import json
import sys
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

D = Decimal
REVENUE = "initial addons upgrades renewals".split()
COST = "refunds chargebacks fees delivery".split()
METRICS = REVENUE + COST + ["ad_spend"]
FIELDS = ["arm", "days", "currency", "assigned", "payers"] + METRICS


def number(value, label, integer=False, positive=False):
    try:
        result = D(str(value))
    except InvalidOperation:
        raise ValueError(f"{label} must be numeric") from None
    if not result.is_finite() or result < 0 or result > D("1e18"):
        raise ValueError(f"{label} outside allowed range 0..1e18")
    if integer and result != result.to_integral_value():
        raise ValueError(f"{label} must be an integer")
    if positive and not result:
        raise ValueError(f"{label} must be positive")
    return result


def ratio(x, y, scale=1):
    return x * scale / y if x is not None and y else None


def diff(a, b):
    return None if a is None or b is None else b - a


def total(row, keys):
    if any(row[k] is None for k in keys):
        return None
    return sum(row[k] for k in keys)


def analyze(row):
    n = number(row["assigned"], "assigned", True, True)
    p = number(row["payers"], "payers", True)
    if p > n:
        raise ValueError("payers exceeds assigned")
    money = {k: number(row[k], k) if row[k].strip() else None for k in METRICS}
    gross = total(money, REVENUE)
    if not p and any(money[k] for k in REVENUE):
        raise ValueError("new-payer cohort has receipts but no payers")
    contribution = diff(total(money, COST), gross)
    spend = money["ad_spend"]
    return {
        "payer_pct": ratio(p, n, 100),
        "cac": ratio(spend, p),
        "gross_per_1000": ratio(gross, n, 1000),
        "addon_per_1000": ratio(money["addons"], n, 1000),
        "contribution_per_payer": ratio(contribution, p),
        "contribution_per_1000": ratio(contribution, n, 1000),
        "after_ads_per_1000": ratio(diff(spend, contribution), n, 1000),
        "contribution_over_ad_spend": ratio(contribution, spend),
    }


def compare(handle):
    reader = csv.DictReader(handle)
    if sorted(reader.fieldnames or []) != sorted(FIELDS):
        raise ValueError("expected exactly these headers: " + ",".join(FIELDS))
    arms = {}
    windows = set()
    for row in reader:
        if None in row or None in row.values():
            raise ValueError("wrong column count")
        arm = row["arm"]
        if arm not in ("A", "B") or arm in arms:
            raise ValueError("expected one A and one B")
        currency = row["currency"]
        if len(currency) != 3 or not currency.isascii() or not currency.isalpha() or not currency.isupper():
            raise ValueError("currency needs a three-letter uppercase code")
        windows.add((int(number(row["days"], "days", True, True)), currency))
        arms[arm] = analyze(row)
    if set(arms) != {"A", "B"} or len(windows) != 1:
        raise ValueError("A and B must both exist and use the same horizon and currency")
    days, currency = windows.pop()
    delta = {k: diff(arms["A"][k], arms["B"][k]) for k in arms["A"]}
    return {"days": days, "currency": currency, **arms, "B_minus_A": delta}


def switching(new_count, low_value, lost_count, full_value):
    added = number(new_count, "new_count", True) * number(low_value, "low_value")
    full = number(full_value, "full_value", positive=True)
    return {"break_even_displaced": added / full,
            "change": added - number(lost_count, "lost_count", True) * full}


def recovery(base_count, base_value, test_count, test_value):
    base = number(base_count, "base_count", True) * number(base_value, "base_value")
    price = number(test_value, "test_value", positive=True)
    return {"break_even_recoveries": base / price,
            "change": number(test_count, "test_count", True) * price - base}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    cmd = commands.add_parser("compare", help="compare two cohort rows from a CSV or stdin (-)")
    cmd.add_argument("csv")
    for action, fields in (("switch", "new_count low_value lost_count full_value"),
                           ("retry", "base_count base_value test_count test_value")):
        cmd = commands.add_parser(action)
        for field in fields.split():
            cmd.add_argument(field)
    args = vars(parser.parse_args())
    action = args.pop("action")
    try:
        if action == "compare":
            if args["csv"] == "-":
                result = compare(sys.stdin)
            else:
                with open(args["csv"], encoding="utf-8-sig", newline="") as handle:
                    result = compare(handle)
        else:
            result = (switching if action == "switch" else recovery)(**args)
    except (ValueError, OSError, csv.Error, InvalidOperation) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, default=lambda d: str(round_decimal(d))))


def round_decimal(value):
    # Preserve full precision during calculation. Use strings for report values.
    if abs(value) >= D("1e21"):
        return value
    return value.quantize(D("0.0001"), rounding=ROUND_HALF_UP)


if __name__ == "__main__":
    main()
