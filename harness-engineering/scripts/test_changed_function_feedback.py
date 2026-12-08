"""Replay the invoice fixture against a misleading structural improvement."""

import ast
import json
import runpy
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FIXTURE = ROOT / "agent-evals-and-observability/scripts/test_sequential_coding_example.py"

INLINE_REFUND = """\
        if currency == "USD":
            amount = invoice["amount"] - invoice.get("refund", 0)
        else:
            amount = invoice["amount"] - invoice.get("refund", 0)
"""
NET_AMOUNT = """\
def net_amount(invoice):
    currency = invoice["currency"]
    if currency == "USD":
        return invoice["amount"] - invoice.get("refund", 0)
    return invoice["amount"] - invoice.get("refund", 0)


"""
USD_ONLY_POLICY = NET_AMOUNT.replace(
    '    if currency == "USD":\n',
    '    if currency == "USD":\n'
    '        if invoice.get("refund_status") == "pending":\n'
    '            return invoice["amount"]\n',
)
SHARED_POLICY = """\
def net_amount(invoice):
    amount = invoice["amount"]
    if invoice.get("refund_status") == "pending":
        return amount
    return amount - invoice.get("refund", 0)


"""


def branch_counts(source: str) -> dict[str, int]:
    """Count if statements in this small, top-level-function fixture."""
    return {
        node.name: sum(isinstance(child, ast.If) for child in ast.walk(node))
        for node in ast.parse(source).body
        if isinstance(node, ast.FunctionDef)
    }


def export_totals(candidate: Path, refund_status: str) -> str:
    invoices = [
        {"currency": currency, "amount": 20, "refund": 3, "refund_status": refund_status}
        for currency in ("USD", "EUR")
    ]
    return subprocess.run(
        [sys.executable, "-I", str(candidate)],
        input=json.dumps(invoices),
        capture_output=True,
        text=True,
        check=True,
        timeout=5,
    ).stdout


class ChangedFunctionFeedbackExampleTest(unittest.TestCase):
    def test_lower_export_count_can_hide_a_remaining_refund_rule(self) -> None:
        fixture = runpy.run_path(str(FIXTURE))
        refund_source = fixture["REFUNDS"]
        inline = refund_source.replace(
            '        amount = invoice["amount"] - invoice.get("refund", 0)\n', INLINE_REFUND
        )
        extracted = refund_source.replace(
            'amount = invoice["amount"] - invoice.get("refund", 0)', "amount = net_amount(invoice)"
        ).replace("def export(", NET_AMOUNT + "def export(")
        self.assertEqual(branch_counts(fixture["MIXED_CURRENCY"]), {"export": 0})
        self.assertEqual(branch_counts(inline), {"export": 1})
        self.assertEqual(branch_counts(extracted), {"net_amount": 1, "export": 0})

        # Both synthetic variants inherit the earlier code and use the same checks.
        with tempfile.TemporaryDirectory() as directory:
            candidate = Path(directory) / "export.py"
            for source in (inline, extracted):
                candidate.write_text(fixture["STARTER"], encoding="utf-8")
                parent = fixture["receipt"](candidate)
                for step, snapshot in enumerate(
                    (fixture["SINGLE_CURRENCY"], fixture["MIXED_CURRENCY"], source)
                ):
                    parent, latest, cumulative = fixture["checkpoint"](
                        candidate, parent, snapshot, step
                    )
                    self.assertEqual((latest, cumulative), (True, True))

            usd_only = extracted.replace(NET_AMOUNT, USD_ONLY_POLICY)
            candidate.write_text(usd_only, encoding="utf-8")
            self.assertEqual(branch_counts(usd_only)["export"], 0)
            self.assertEqual(
                export_totals(candidate, "pending"), "currency,total_minor\nEUR,17\nUSD,20\n"
            )

            shared = extracted.replace(NET_AMOUNT, SHARED_POLICY)
            candidate.write_text(shared, encoding="utf-8")
            self.assertEqual(branch_counts(shared), {"net_amount": 1, "export": 0})
            self.assertTrue(fixture["verify"](candidate, range(3)))
            self.assertEqual(
                export_totals(candidate, "pending"), "currency,total_minor\nEUR,20\nUSD,20\n"
            )
            self.assertEqual(
                export_totals(candidate, "settled"), "currency,total_minor\nEUR,17\nUSD,17\n"
            )


if __name__ == "__main__":
    unittest.main()
