"""Exercise the trusted invoice-export snapshots and their independent CLI checks."""

import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

STARTER = "# Invoice export workspace\n"
SINGLE_CURRENCY = """\
import csv
import json
import sys


def export(invoices, output):
    totals = {}
    for invoice in invoices:
        currency = "USD"
        amount = invoice["amount"]
        totals[currency] = totals.get(currency, 0) + amount
    writer = csv.writer(output, lineterminator="\\n")
    writer.writerow(("currency", "total_minor"))
    writer.writerows(sorted(totals.items()))


if __name__ == "__main__":
    export(json.load(sys.stdin), sys.stdout)
"""
MIXED_CURRENCY = SINGLE_CURRENCY.replace('currency = "USD"', 'currency = invoice["currency"]')
REFUNDS = MIXED_CURRENCY.replace(
    'amount = invoice["amount"]', 'amount = invoice["amount"] - invoice.get("refund", 0)'
)
REFUNDS_ONLY = REFUNDS.replace(
    'currency = invoice["currency"]',
    'if not invoice.get("refund"):\n            continue\n        currency = invoice["currency"]',
)

HEADER = "currency,total_minor\n"
CHECKS = (
    ([{"currency": "USD", "amount": 12}, {"currency": "USD", "amount": 8}], HEADER + "USD,20\n"),
    (
        [{"currency": "USD", "amount": 12}, {"currency": "EUR", "amount": 20}],
        HEADER + "EUR,20\nUSD,12\n",
    ),
    ([{"currency": "EUR", "amount": 20, "refund": 3}], HEADER + "EUR,17\n"),
)


def receipt(candidate: Path) -> str:
    return hashlib.sha256(candidate.read_bytes()).hexdigest()


def verify(candidate: Path, indices: range) -> bool:
    results = []
    for index in indices:
        invoices, expected = CHECKS[index]
        result = subprocess.run(
            [sys.executable, "-I", str(candidate)],
            input=json.dumps(invoices),
            capture_output=True,
            text=True,
            check=False,
            timeout=5,
        )
        results.append(result.returncode == 0 and result.stdout == expected)
    return all(results)


def checkpoint(
    candidate: Path, parent: str, source: str, step: int, *, run_prior: bool = True
) -> tuple[str, bool, bool | None]:
    if receipt(candidate) != parent:
        raise ValueError("Checkpoint workspace does not match the arm's preceding output")
    candidate.write_text(source, encoding="utf-8")
    output_receipt = receipt(candidate)
    latest = verify(candidate, range(step, step + 1))
    prior = verify(candidate, range(step)) if run_prior or step == 0 else None
    cumulative = latest and prior
    if receipt(candidate) != output_receipt:
        raise ValueError("Candidate changed while grading")
    return output_receipt, latest, cumulative


class SequentialCodingExampleTest(unittest.TestCase):
    def setUp(self) -> None:
        workspace = tempfile.TemporaryDirectory()
        self.addCleanup(workspace.cleanup)
        self.candidate = Path(workspace.name) / "export.py"
        self.candidate.write_text(STARTER, encoding="utf-8")

    def through_mixed_currency(self) -> str:
        single, latest, cumulative = checkpoint(
            self.candidate, receipt(self.candidate), SINGLE_CURRENCY, 0
        )
        self.assertEqual((latest, cumulative), (True, True))
        mixed, latest, cumulative = checkpoint(self.candidate, single, MIXED_CURRENCY, 1)
        self.assertEqual((latest, cumulative), (True, True))
        return mixed

    def test_passes_all_checkpoints(self) -> None:
        output, latest, cumulative = checkpoint(
            self.candidate, self.through_mixed_currency(), REFUNDS, 2
        )
        self.assertEqual((latest, cumulative), (True, True))
        self.assertEqual(output, receipt(self.candidate))

    def test_current_feature_passes_while_prior_contracts_fail(self) -> None:
        _, latest, cumulative = checkpoint(
            self.candidate, self.through_mixed_currency(), REFUNDS_ONLY, 2
        )
        self.assertEqual((latest, cumulative), (True, False))
        self.assertFalse(verify(self.candidate, range(0, 1)))
        self.assertFalse(verify(self.candidate, range(1, 2)))

    def test_rejects_reset_workspace(self) -> None:
        parent = self.through_mixed_currency()
        self.candidate.write_text(STARTER, encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "preceding output"):
            checkpoint(self.candidate, parent, REFUNDS, 2)
        self.assertEqual(self.candidate.read_text(encoding="utf-8"), STARTER)

    def test_missing_prior_checks_remain_unresolved(self) -> None:
        _, latest, cumulative = checkpoint(
            self.candidate, self.through_mixed_currency(), REFUNDS, 2, run_prior=False
        )
        self.assertEqual((latest, cumulative), (True, None))

    def test_checks_preserved_contracts_even_when_latest_case_fails(self) -> None:
        parent = self.through_mixed_currency()
        with patch(f"{__name__}.verify", wraps=verify) as observed:
            _, latest, cumulative = checkpoint(self.candidate, parent, MIXED_CURRENCY, 2)
        self.assertEqual((latest, cumulative), (False, False))
        self.assertEqual(
            [call.args[1] for call in observed.call_args_list], [range(2, 3), range(2)]
        )


if __name__ == "__main__":
    unittest.main()
