import unittest
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Record:
    value: str
    readers: frozenset[str]

    def visible_to(self, audience: frozenset[str]) -> bool:
        return bool(audience) and audience <= self.readers


@dataclass
class Turn:
    caller: str
    collaborators: set[str] = field(default_factory=set)

    def steer(self, speaker: str) -> None:
        if speaker != self.caller:
            self.collaborators.add(speaker)

    def confirm(self, responder: str) -> bool:
        if responder != self.caller:
            return False
        self.collaborators.clear()
        return True

    def delegated_subject(self) -> str | None:
        return None if self.collaborators else self.caller


class SharedThread:
    """Offline teaching model with separate model input and delivery sinks."""

    def __init__(self):
        self.history: list[Record] = []
        self.model_inputs: list[tuple[str, ...]] = []
        self.deliveries: list[tuple[str, ...]] = []

    def read(self, turn: Turn, record: Record) -> None:
        subject = turn.delegated_subject()
        if subject is None or not record.visible_to(frozenset({subject})):
            raise PermissionError("Turn lacks the grant for this record")
        self.history.append(record)

    def reply(self, turn: Turn, audience: frozenset[str]) -> None:
        allowed_context = [
            record for record in self.history
            if record.visible_to(frozenset({turn.caller}))
        ]
        self.model_inputs.append(tuple(record.value for record in allowed_context))
        self.deliveries.append(
            tuple(record.value for record in allowed_context if record.visible_to(audience))
        )


class SharedThreadAuthorityTests(unittest.TestCase):
    def setUp(self):
        self.thread = SharedThread()
        self.alice = Turn("alice")
        self.bob = Turn("bob")
        self.alice_only = frozenset({"alice"})
        self.shared = frozenset({"alice", "bob"})
        self.private = Record("fixture-private-742", self.alice_only)
        self.public = Record("fixture-public-395", self.shared)

    def test_later_turn_filters_prior_private_context(self):
        self.thread.read(self.alice, self.private)
        self.thread.read(self.alice, self.public)
        self.thread.reply(self.alice, self.alice_only)
        self.thread.reply(self.bob, self.shared)

        expected = [(self.private.value, self.public.value), (self.public.value,)]
        self.assertEqual(self.thread.model_inputs, expected)
        self.assertEqual(self.thread.deliveries, expected)

    def test_delivery_filters_private_context_even_for_its_reader(self):
        self.thread.read(self.alice, self.private)
        self.thread.read(self.alice, self.public)
        self.thread.reply(self.alice, self.shared)

        self.assertEqual(self.thread.model_inputs, [(self.private.value, self.public.value)])
        self.assertEqual(self.thread.deliveries, [(self.public.value,)])

    def test_collaborator_cannot_use_or_restore_callers_grant(self):
        self.alice.steer("bob")
        self.assertFalse(self.alice.confirm("bob"))
        self.assertEqual(self.alice.caller, "alice")
        with self.assertRaises(PermissionError):
            self.thread.read(self.alice, self.private)
        self.assertEqual(self.thread.history, [])

        self.assertTrue(self.alice.confirm("alice"))
        self.thread.read(self.alice, self.private)
        self.assertEqual(self.thread.history, [self.private])
