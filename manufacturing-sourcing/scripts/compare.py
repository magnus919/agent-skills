#!/usr/bin/env python3
"""Compare explicitly priced manufacturing scenarios without network access."""
import argparse
import json
import sys
from datetime import date
from decimal import Decimal, ROUND_HALF_UP, InvalidOperation
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def amount(value):
    require(type(value) in (str, int, Decimal), "expected numeric value")
    number = Decimal(value)
    require(number.is_finite() and 0 <= number <= 10**12, "invalid amount")
    require(number.as_tuple().exponent >= -8, "maximum eight decimal places")
    return number


def money(number):
    return str(number.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def unique(rows, seen):
    require(isinstance(rows, list) and rows, "expected nonempty list")
    for row in rows:
        key = row["id"]
        require(isinstance(key, str) and key.strip() and key not in seen,
                "empty or duplicate id")
        seen.add(key)
        yield row


def evaluate(offer, currency):
    require(offer["currency"] == currency, "currency mismatch")
    starts, sold, runs, months = (offer[k] for k in
                                  ("starts", "sold", "runs", "months"))
    require(all(type(n) is int and 0 < n <= 10**9 for n in (starts, sold, runs)),
            "positive integer counts required")
    require(type(months) is int and 0 <= months <= 1200, "invalid horizon")
    rate = amount(offer["yield"])
    require(0 < rate <= 1, "invalid yield")
    good = int(starts * rate) * runs
    require(0 < sold <= good, "sales exceed saleable quantity")
    factors = {"once": 1, "run": runs, "start": starts * runs, "accepted": good}
    seen = set()
    charges = {c["id"]: amount(c["amount"]) * factors[c["basis"]]
               for c in unique(offer["charges"], seen)}
    cost = sum(charges.values())
    remaining = charges.copy()
    service = months * amount(offer["monthly_service"])
    net = amount(offer["price"]) - amount(offer["selling_cost"]) - service
    ledger = []
    for event in unique(offer["events"], seen):
        day = date.fromisoformat(event["date"])
        kind = event["kind"]
        require(kind in ("receipt", "payment", "other"), "invalid event kind")
        value = amount(event["amount"])
        require(value > 0, "zero event")
        if kind == "payment":
            remaining[event["charge"]] -= value
        ledger.append((day, kind == "receipt", value))
    require(not any(remaining.values()), "payments must match each charge")
    balance = peak = before = Decimal(0)
    received = False
    peak_date = before_date = None
    for day, receipt, value in sorted(ledger):
        balance += -value if receipt else value
        received |= receipt
        if balance > peak:
            peak, peak_date = balance, day.isoformat()
        if not received and balance > before:
            before, before_date = balance, day.isoformat()
    return dict(id=offer["id"], currency=currency, saleable=good, unsold=good-sold,
                total=money(cost), per_saleable=money(cost/good),
                obsolete_per_sale=money(cost/sold),
                contribution=money(net-cost/good),
                obsolete_contribution=money(net-cost/sold),
                service_per_sale=money(service),
                peak=money(peak), peak_date=peak_date,
                pre_receipt=money(before), pre_receipt_date=before_date,
                receipt_modeled=received)


def compare(data):
    currency = data["currency"]
    require(isinstance(currency, str) and len(currency) == 3 and
            currency.isascii() and currency.isalpha() and currency.isupper(),
            "use three-letter currency")
    return [evaluate(row, currency) for row in unique(data["offers"], set())]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.file.read_text(encoding="utf-8"), parse_float=Decimal)
        print(json.dumps(compare(payload), indent=2))
    except (ValueError, KeyError, TypeError, InvalidOperation, OSError) as exc:
        print(f"Invalid comparison: {exc}", file=sys.stderr)
        sys.exit(2)
