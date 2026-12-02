"""Run offline with python3 -m unittest discover -s scripts -p test_workflow_delivery.py."""

import asyncio
import importlib.util
import unittest
from contextlib import aclosing
from pathlib import Path

SPEC = importlib.util.spec_from_file_location(
    "workflow_delivery", Path(__file__).with_name("workflow_delivery.py")
)
adapter = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(adapter)

LEAF = adapter.Output("run-7", "leaf-1", "devto", "Source temporarily unavailable")
ANSWER = adapter.Output("run-7", "answer-1", "integrator", "Repository results")
DONE = adapter.Terminal("run-7", "complete", "answer-1")


async def replay(*events):
    for event in events:
        yield event


class Destination:
    def __init__(self, *, lose_ack=False, receipt_visible=True):
        self.accepted = {}
        self.lose_ack = lose_ack
        self.receipt_visible = receipt_visible
        self.effects = 0

    async def send(self, key, output):
        if key not in self.accepted:
            self.accepted[key] = output
            self.effects += 1
        if self.accepted[key] != output:
            raise ValueError("delivery key reused with a different output")
        if self.lose_ack:
            raise adapter.ReceiptUnknown

    async def receipt(self, key, output):
        return self.receipt_visible and self.accepted.get(key) == output


async def run(events, destination, **kwargs):
    return await adapter.deliver(events, "run-7", "integrator", destination, **kwargs)


class WorkflowDeliveryTests(unittest.IsolatedAsyncioTestCase):
    async def test_first_output_close_cancels_sibling(self):
        async def workflow(started, cancelled):
            async def sibling():
                started.set()
                try:
                    await asyncio.Future()
                finally:
                    cancelled.set()

            async with asyncio.TaskGroup() as tasks:
                tasks.create_task(sibling())
                await started.wait()
                yield LEAF

        started = asyncio.Event()
        cancelled = asyncio.Event()
        saw_close = False
        try:
            async with aclosing(workflow(started, cancelled)) as stream:
                async for event in stream:
                    self.assertEqual(event, LEAF)
                    break
        except* GeneratorExit:
            saw_close = True
        self.assertTrue(saw_close)
        self.assertTrue(cancelled.is_set())

    async def test_latest_leaf_cannot_replace_designated_output(self):
        late_leaf = (ANSWER, DONE, LEAF)
        for events in [(LEAF, ANSWER, DONE), late_leaf]:
            with self.subTest(events=events):
                destination = Destination()
                result = await run(replay(*events), destination)
                self.assertEqual(result, adapter.Delivery("complete", "delivered"))
                self.assertEqual(list(destination.accepted.values()), [ANSWER])
        # A last-output selector would send the leaf in the second ordering.
        self.assertEqual(late_leaf[-1], LEAF)

    async def test_required_output_and_terminal_must_belong_to_this_invocation(self):
        stale = adapter.Output("run-6", "answer-1", "integrator", "Old result")
        old_terminal = adapter.Terminal("run-6", "complete", "answer-1")
        wrong_output = adapter.Output("run-7", "different-id", "integrator", "Other result")
        for events in [
            (LEAF, DONE),
            (stale, DONE),
            (wrong_output, DONE),
            (ANSWER, old_terminal),
            (ANSWER,),
        ]:
            with self.subTest(events=events):
                destination = Destination()
                self.assertEqual(
                    await run(replay(*events), destination),
                    adapter.Delivery("incomplete", "not_sent"),
                )
                self.assertFalse(destination.accepted)

    async def test_conflicting_output_or_terminal_drains_without_sending(self):
        altered = adapter.Output("run-7", "answer-1", "integrator", "Different text")
        second_terminal = adapter.Terminal("run-7", "incomplete")
        for conflict, expected in [
            (altered, "invalid_output"),
            (second_terminal, "invalid_terminal"),
        ]:
            drained = asyncio.Event()

            async def conflicting():
                yield ANSWER
                yield DONE
                yield conflict
                drained.set()

            with self.subTest(expected=expected):
                destination = Destination()
                self.assertEqual(
                    await run(conflicting(), destination),
                    adapter.Delivery(expected, "not_sent"),
                )
                self.assertTrue(drained.is_set())
                self.assertFalse(destination.accepted)

    async def test_partial_delivery_requires_the_callers_policy(self):
        partial = adapter.Terminal("run-7", "partial", "answer-1")
        for allowed, expected in [
            (False, adapter.Delivery("incomplete", "not_sent")),
            (True, adapter.Delivery("partial", "delivered")),
        ]:
            destination = Destination()
            result = await run(replay(ANSWER, partial), destination, allow_partial=allowed)
            self.assertEqual(result, expected)
            self.assertEqual(list(destination.accepted.values()), [ANSWER] if allowed else [])

    async def test_deadline_closes_stalled_stream_without_sending(self):
        closed = asyncio.Event()

        async def stalled():
            try:
                yield ANSWER
                await asyncio.Future()
            finally:
                closed.set()

        destination = Destination()
        result = await run(stalled(), destination, deadline=asyncio.get_running_loop().time())
        self.assertEqual(result, adapter.Delivery("deadline", "not_sent"))
        self.assertTrue(closed.is_set())
        self.assertFalse(destination.accepted)

    async def test_upstream_cancellation_and_failure_keep_output_internal(self):
        async def broken():
            yield ANSWER
            raise adapter.StreamFailed

        destination = Destination()
        self.assertEqual(
            await run(broken(), destination),
            adapter.Delivery("stream_failed", "not_sent"),
        )
        self.assertEqual(
            await run(replay(ANSWER, adapter.Terminal("run-7", "cancelled")), destination),
            adapter.Delivery("cancelled", "not_sent"),
        )
        self.assertFalse(destination.accepted)

    async def test_caller_cancellation_closes_stream_and_propagates(self):
        waiting = asyncio.Event()
        closed = asyncio.Event()

        async def stalled():
            try:
                yield ANSWER
                waiting.set()
                await asyncio.Future()
            finally:
                closed.set()

        destination = Destination()
        delivery = asyncio.create_task(run(stalled(), destination))
        await waiting.wait()
        delivery.cancel()
        with self.assertRaises(asyncio.CancelledError):
            await delivery
        self.assertTrue(closed.is_set())
        self.assertFalse(destination.accepted)

    async def test_retry_reuses_key_and_reconciles_lost_receipt(self):
        destination = Destination(lose_ack=True, receipt_visible=False)
        self.assertEqual(
            await run(replay(ANSWER, DONE), destination),
            adapter.Delivery("complete", "unknown"),
        )
        destination.receipt_visible = True
        self.assertEqual(
            await run(replay(ANSWER, DONE), destination),
            adapter.Delivery("complete", "delivered"),
        )
        self.assertEqual(destination.effects, 1)
        self.assertEqual(destination.accepted, {("run-7", "reply"): ANSWER})
