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


@dataclass
class ParkedApproval:
    """Workflow record retained while its worker is replaced."""

    operation: Operation
    approver: str
    accepted_delivery: str | None = None
    dispatch_started: bool = False
    receipt: Receipt | None = None


class ApprovalWorker:
    def __init__(self, runtime: OffboardingFixture, approval: ParkedApproval):
        self.runtime = runtime
        self.approval = approval

    def resume(self, delivery: str, responder: str, *, checkpoint: bool = True):
        record = self.approval
        if responder != record.approver:
            return None
        if record.accepted_delivery not in (None, delivery):
            return None
        record.accepted_delivery = delivery
        if record.receipt is not None:
            return record.receipt

        if record.dispatch_started:
            record.receipt = self.runtime.reconcile(record.operation)
            return record.receipt

        record.dispatch_started = True
        receipt = self.runtime.dispatch(record.operation)
        if checkpoint:
            record.receipt = receipt
        return receipt


class ParkedApprovalDrillTest(unittest.TestCase):
    def setUp(self):
        self.runtime = OffboardingFixture()
        self.operation = Operation(
            "approved-queue-note",
            "former-user",
            "append-note",
            "team-queue",
            "former-user",
            "former-user",
            "personal-inbox",
        )
        self.runtime.grants[self.operation.grant] = (
            self.operation.requester, self.operation.actor, self.operation.subject,
            self.operation.action, self.operation.target,
        )
        self.record = ParkedApproval(self.operation, "support-supervisor")
        self.worker = ApprovalWorker(self.runtime, self.record)

    def replacement(self):
        return ApprovalWorker(self.runtime, self.record)

    def test_approval_arriving_after_revocation_causes_no_effect(self):
        self.runtime.offboard(successor="incoming-sponsor")
        replacement = self.replacement()

        result = replacement.resume("approve-1", "support-supervisor")
        duplicate = replacement.resume("approve-1", "support-supervisor")

        self.assertEqual(result.outcome, "held-no-current-grant")
        self.assertEqual(result.policy, "after-offboarding")
        self.assertEqual(duplicate, result)
        self.assertEqual(self.runtime.connector.calls, [])
        self.assertEqual(self.runtime.connector.committed, {})

    def test_current_grant_allows_one_effect_on_duplicate_delivery(self):
        replacement = self.replacement()

        self.assertIsNone(replacement.resume("approve-1", "former-user"))
        self.assertEqual(self.runtime.connector.calls, [])
        result = replacement.resume("approve-1", "support-supervisor")
        duplicate = self.replacement().resume("approve-1", "support-supervisor")

        self.assertEqual(result.outcome, "committed")
        self.assertEqual(duplicate, result)
        self.assertEqual(self.runtime.connector.calls, [self.operation])
        self.assertEqual(self.runtime.connector.committed, {self.operation.attempt: self.operation})

    def test_lost_checkpoint_reconciles_committed_effect_without_writing_again(self):
        self.worker.resume("approve-1", "support-supervisor", checkpoint=False)
        self.assertIsNone(self.record.receipt)

        result = self.replacement().resume("approve-1", "support-supervisor")

        self.assertEqual(result.outcome, "observed-committed")
        self.assertEqual(self.runtime.connector.calls, [self.operation])
        self.assertEqual(self.runtime.connector.committed, {self.operation.attempt: self.operation})

    def test_missing_downstream_receipt_after_dispatch_started_holds(self):
        self.record.accepted_delivery = "approve-1"
        self.record.dispatch_started = True

        result = self.replacement().resume("approve-1", "support-supervisor")

        self.assertEqual(result.outcome, "held-unresolved-effect")
        self.assertEqual(self.runtime.connector.calls, [])
        self.assertEqual(self.runtime.connector.committed, {})


if __name__ == "__main__":
    unittest.main()
