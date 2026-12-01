"""Offline support-triage drill with independently observed downstream effects."""

import unittest
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Operation:
    attempt: str
    requester: str
    action: str
    target: str
    actor: str
    subject: str | None
    grant: str


@dataclass(frozen=True)
class Receipt:
    operation: Operation
    policy: str
    outcome: str


class ConnectorFixture:
    def __init__(self):
        self.sessions = {"support-app", "former-user"}
        self.committed = {}
        self.calls = []

    def apply(self, operation):
        self.calls.append(operation)
        if operation.actor not in self.sessions:
            return "denied"
        self.committed[operation.attempt] = operation
        return "committed"


class OffboardingFixture:
    def __init__(self):
        self.connector = ConnectorFixture()
        self.grants = {
            "queue-scan": ("support-scheduler", "support-app", None, "scan", "team-queue"),
            "personal-inbox": ("former-user", "former-user", "former-user", "lookup", "private-inbox"),
        }
        self.sponsor = "departing-sponsor"
        self.administrators = {"runtime-operator", "former-user"}
        self.revision = "before-offboarding"
        self.receipts = []

    def offboard(self, successor):
        self.sponsor = successor
        self.administrators.remove("former-user")
        del self.grants["personal-inbox"]
        self.connector.sessions.remove("former-user")
        self.revision = "after-offboarding"

    def record(self, operation, outcome):
        receipt = Receipt(operation, self.revision, outcome)
        self.receipts.append(receipt)
        return receipt

    def dispatch(self, operation):
        binding = (
            operation.requester, operation.actor, operation.subject, operation.action, operation.target
        )
        if self.sponsor is None:
            return self.record(operation, "held-no-sponsor")
        if self.grants.get(operation.grant) != binding:
            return self.record(operation, "held-no-current-grant")
        return self.record(operation, self.connector.apply(operation))

    def reconcile(self, operation):
        outcome = self.connector.committed.get(operation.attempt)
        if outcome == operation:
            return self.record(operation, "observed-committed")
        return self.record(operation, "held-unresolved-effect")


SCHEDULED = Operation(
    "scheduled", "support-scheduler", "scan", "team-queue", "support-app", None, "queue-scan"
)
INTERACTIVE = Operation(
    "interactive",
    "former-user",
    "lookup",
    "private-inbox",
    "former-user",
    "former-user",
    "personal-inbox",
)


class OffboardingDrillTest(unittest.TestCase):
    def setUp(self):
        self.drill = OffboardingFixture()

    def test_successor_retains_workload_principal_but_cannot_reuse_departed_grant(self):
        before = self.drill.dispatch(replace(SCHEDULED, attempt="before"))
        queued = replace(INTERACTIVE, attempt="queued-before-offboarding")
        self.drill.offboard(successor="incoming-sponsor")

        after = self.drill.dispatch(SCHEDULED)
        lookup = self.drill.dispatch(INTERACTIVE)
        wake = self.drill.dispatch(queued)

        self.assertEqual(self.drill.sponsor, "incoming-sponsor")
        self.assertEqual(self.drill.administrators, {"runtime-operator"})
        self.assertEqual(before.outcome, "committed")
        self.assertEqual(after, Receipt(SCHEDULED, "after-offboarding", "committed"))
        self.assertEqual(before.operation.actor, after.operation.actor)
        self.assertEqual(self.drill.connector.committed["scheduled"], SCHEDULED)
        self.assertEqual(lookup, Receipt(INTERACTIVE, "after-offboarding", "held-no-current-grant"))
        self.assertEqual(wake, Receipt(queued, "after-offboarding", "held-no-current-grant"))
        self.assertEqual(set(self.drill.connector.committed), {"before", "scheduled"})
        self.assertEqual(self.drill.connector.calls, [before.operation, after.operation])
        self.assertEqual(self.drill.receipts, [before, after, lookup, wake])

    def test_reconciles_prior_effect_and_checks_residual_session_at_connector(self):
        prior = replace(INTERACTIVE, attempt="committed-before-offboarding")
        missing = replace(INTERACTIVE, attempt="missing-downstream-receipt")
        self.assertEqual(self.drill.dispatch(prior).outcome, "committed")
        self.drill.offboard(successor="incoming-sponsor")

        self.assertEqual(self.drill.connector.apply(INTERACTIVE), "denied")
        self.assertEqual(
            self.drill.reconcile(prior), Receipt(prior, "after-offboarding", "observed-committed")
        )
        self.assertEqual(
            self.drill.reconcile(missing),
            Receipt(missing, "after-offboarding", "held-unresolved-effect"),
        )
        self.assertEqual(self.drill.connector.committed, {prior.attempt: prior})
        self.assertEqual(self.drill.connector.calls, [prior, INTERACTIVE])

    def test_no_successor_holds_scheduled_work(self):
        self.drill.offboard(successor=None)
        self.assertEqual(
            self.drill.dispatch(SCHEDULED), Receipt(SCHEDULED, "after-offboarding", "held-no-sponsor")
        )
        self.assertEqual(self.drill.connector.committed, {})


if __name__ == "__main__":
    unittest.main()
