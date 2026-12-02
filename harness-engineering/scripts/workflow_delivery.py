"""Offline example of a workflow reply adapter. Python 3.11+, standard library."""

import asyncio
from contextlib import aclosing
from dataclasses import dataclass


@dataclass(frozen=True)
class Output:
    invocation: str
    output_id: str
    producer: str
    text: str


@dataclass(frozen=True)
class Terminal:
    invocation: str
    disposition: str
    output_id: str | None = None


@dataclass(frozen=True)
class Delivery:
    workflow: str
    destination: str


class StreamFailed(Exception):
    """The upstream adapter translated a known stream failure."""


class ReceiptUnknown(Exception):
    """The destination may already have applied the send."""


async def select_output(events, invocation, producer, deadline, allow_partial):
    outputs = {}
    terminal = None
    invalid = None
    timeout = asyncio.timeout_at(deadline)
    try:
        async with aclosing(events), timeout:
            async for event in events:
                if event.invocation != invocation:
                    continue
                if isinstance(event, Output) and event.producer == producer:
                    if event.output_id in outputs and outputs[event.output_id] != event:
                        invalid = "invalid_output"
                    outputs[event.output_id] = event
                if isinstance(event, Terminal):
                    if terminal is not None and event != terminal:
                        invalid = "invalid_terminal"
                    terminal = event
    except StreamFailed:
        return "stream_failed", None
    except TimeoutError:
        if timeout.expired():
            return "deadline", None
        raise

    if invalid is not None:
        return invalid, None
    if terminal is None:
        return "incomplete", None
    if terminal.disposition == "cancelled":
        return "cancelled", None
    if terminal.disposition == "incomplete":
        return "incomplete", None
    output = outputs.get(terminal.output_id)
    allowed = {"complete", "partial"} if allow_partial else {"complete"}
    if terminal.disposition in allowed and output and output.text.strip():
        return terminal.disposition, output
    return "incomplete", None


async def deliver(events, invocation, producer, destination, deadline=None, allow_partial=False):
    """Publish only an accepted output. Caller cancellation propagates."""
    outcome, output = await select_output(
        events, invocation, producer, deadline, allow_partial
    )
    if output is None:
        return Delivery(outcome, "not_sent")

    # This example has one final reply per invocation and destination.
    # The destination contract binds that key to the immutable selected output.
    key = (invocation, "reply")
    try:
        await destination.send(key, output)
    except ReceiptUnknown:
        accepted = await destination.receipt(key, output)
        return Delivery(outcome, "delivered" if accepted else "unknown")
    return Delivery(outcome, "delivered")
