"""Synthetic dispute context fixture with explicit expected reader outputs."""

import json
from dataclasses import dataclass


@dataclass(frozen=True)
class Change:
    arrival: int
    event_time: int
    version: int
    source: str
    key: str
    value: int | str | None


def require(condition, message):
    if not condition:
        raise AssertionError(message)


CHANGES = (
    Change(1, 0, 1, "card", "C7", "active"),
    Change(3, 2, 1, "payment", "P41", 80),
    Change(3, 2, 1, "payment", "P41", 80),  # Delivery retry.
    Change(5, 2, 2, "payment", "P41", 85),  # Correct the original fact.
    Change(5, 2, 1, "card", "C99", "active"),  # Unrelated card with later effective time.
    Change(7, 1, 2, "card", "C7", "restricted"),  # Late effective status.
    Change(8, 4, 3, "card", "C7", "active"),
    Change(9, 9, 3, "payment", "P41", None),  # Delete.
    Change(10, 2, 2, "payment", "P41", 85),  # Stale replay after delete.
)


def latest_by_key(changes):
    latest = {}
    known_versions = {}
    for change in changes:
        key = (change.source, change.key)
        versioned_key = (*key, change.version)
        payload = (change.event_time, change.value)
        if known_versions.setdefault(versioned_key, payload) != payload:
            raise ValueError(f"Conflicting payload for {key} at version {change.version}")
        previous = latest.get(key)
        if previous is None or change.version > previous.version:
            latest[key] = change
    return latest


def card_status_at(observed, effective_through):
    card_history = (
        change for change in observed
        if change.source == "card" and change.key == "C7"
        and change.event_time <= effective_through
    )
    version = max(
        card_history, key=lambda change: (change.event_time, change.version), default=None
    )
    return version.value if version else None


def gold_projection(cutoff, observed_through=None, *, changes=CHANGES):
    if observed_through is None:
        observed_through = {"payment": cutoff, "card": cutoff}
    observed = tuple(
        change for change in changes
        if change.arrival <= min(cutoff, observed_through[change.source])
    )
    latest = latest_by_key(observed)
    payment = latest.get(("payment", "P41"))
    current_card = card_status_at(observed, cutoff)
    if payment is None or payment.value is None:
        return {"payment": None, "status_at_payment": None, "current_card": current_card}

    return {
        "payment": payment.value,
        "status_at_payment": card_status_at(observed, payment.event_time),
        "current_card": current_card,
    }


def read_context(cutoff, observed_through, max_age):
    required = ("payment", "card")
    lagging = [name for name in required if observed_through[name] < cutoff]
    stale = [name for name in lagging if cutoff - observed_through[name] > max_age]
    projection = gold_projection(cutoff, observed_through)
    history_inputs = ("payment", "card")
    if projection["payment"] is None and "payment" not in lagging:
        history_inputs = ()
    field_inputs = {
        "payment": ("payment",),
        "status_at_payment": history_inputs,
        "current_card": ("card",),
    }
    return {
        "status": "partial" if lagging else "current",
        "stale_inputs": stale,
        "provisional_fields": [
            field for field, inputs in field_inputs.items() if set(inputs).intersection(lagging)
        ],
        "observed_through": observed_through,
        **projection,
    }


def main():
    older_conflict = Change(11, 3, 1, "card", "C7", "restricted")
    try:
        latest_by_key((*CHANGES, older_conflict))
    except ValueError as error:
        require("version 1" in str(error), "Unexpected conflict during replay.")
    else:
        raise AssertionError("Conflicting replay of a superseded version was accepted.")

    revised_out_of_order = (
        *(change for change in CHANGES if change.arrival < 7),
        Change(7, 4, 2, "card", "C7", "active"),
        Change(8, 1, 3, "card", "C7", "restricted"),
    )
    delayed = gold_projection(8, changes=revised_out_of_order)
    require(
        delayed == {"payment": 85, "status_at_payment": "restricted", "current_card": "active"},
        "A newer source version at an earlier effective time replaced current card status.",
    )

    expected = {
        4: {"payment": 80, "status_at_payment": "active", "current_card": "active"},
        6: {"payment": 85, "status_at_payment": "active", "current_card": "active"},
        7: {"payment": 85, "status_at_payment": "restricted", "current_card": "restricted"},
        8: {"payment": 85, "status_at_payment": "restricted", "current_card": "active"},
        9: {"payment": None, "status_at_payment": None, "current_card": "active"},
        10: {"payment": None, "status_at_payment": None, "current_card": "active"},
    }
    observed = {cutoff: gold_projection(cutoff) for cutoff in expected}
    require(observed == expected, "The projections diverged from the expected rows.")
    stalled = read_context(8, {"payment": 8, "card": 5}, max_age=2)
    expected_stalled = {
        "status": "partial",
        "stale_inputs": ["card"],
        "provisional_fields": ["status_at_payment", "current_card"],
        "observed_through": {"payment": 8, "card": 5},
        "payment": 85,
        "status_at_payment": "active",
        "current_card": "active",
    }
    require(stalled == expected_stalled, "The stalled-source response diverged from the fixture.")
    stalled_payment = read_context(10, {"payment": 8, "card": 10}, max_age=1)
    require(
        stalled_payment == {
            "status": "partial",
            "stale_inputs": ["payment"],
            "provisional_fields": ["payment", "status_at_payment"],
            "observed_through": {"payment": 8, "card": 10},
            "payment": 85,
            "status_at_payment": "restricted",
            "current_card": "active",
        },
        "Payment staleness must remain visible without marking fresh current card state stale.",
    )
    within_budget = read_context(9, {"payment": 8, "card": 9}, max_age=1)
    require(
        within_budget["status"] == "partial"
        and within_budget["stale_inputs"] == []
        and within_budget["provisional_fields"] == ["payment", "status_at_payment"]
        and within_budget["payment"] == 85,
        "A within-budget frontier gap hid provisional status before a deletion.",
    )
    deleted_and_stale = read_context(10, {"payment": 10, "card": 5}, max_age=1)
    require(
        deleted_and_stale["provisional_fields"] == ["current_card"]
        and deleted_and_stale["payment"] is None
        and deleted_and_stale["status_at_payment"] is None,
        "A stale card source made confirmed payment deletion provisional.",
    )
    require(observed[8]["status_at_payment"] == "restricted", "Late correction was lost.")

    # The scheduled report uses a declared publication cutoff and can be
    # regenerated independently. It records known source state at close.
    first_close = gold_projection(6)
    repaired_close = gold_projection(8)
    require(
        first_close["payment"] == repaired_close["payment"] == 85,
        "Replaying card history changed the payment amount.",
    )
    require(
        first_close["status_at_payment"] != repaired_close["status_at_payment"],
        "The repaired close did not apply the card correction.",
    )
    print(json.dumps({
        "projections": observed,
        "dependency_stall": stalled,
        "payment_stall": stalled_payment,
        "deleted_payment_stale_card": deleted_and_stale,
    }, indent=2))


if __name__ == "__main__":
    main()
