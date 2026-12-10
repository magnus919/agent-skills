#!/usr/bin/env python3
"""Summarize a burnup and calculate explicit constant-rate scenarios."""

import argparse
import json
from pathlib import Path


def label(value, field):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be a nonempty string")
    return value.strip()


def count(value, field, minimum=0):
    if type(value) is not int or value < minimum:
        raise ValueError(f"{field} must be an integer of at least {minimum}")
    return value


def summarize(data):
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    unit = label(data.get("unit"), "unit")
    period_unit = label(data.get("period_unit"), "period_unit")
    snapshots = data.get("snapshots")
    if not isinstance(snapshots, list) or len(snapshots) < 2:
        raise ValueError("snapshots must contain a baseline and at least one later observation")

    observations = []
    periods = set()
    for index, snapshot in enumerate(snapshots):
        field = f"snapshots[{index}]"
        if not isinstance(snapshot, dict):
            raise ValueError(f"{field} must be an object")
        period = label(snapshot.get("period"), f"{field}.period")
        if period in periods:
            raise ValueError(f"duplicate period: {period}")
        periods.add(period)
        scope = count(snapshot.get("scope"), f"{field}.scope")
        done = count(snapshot.get("done"), f"{field}.done")
        if done > scope:
            raise ValueError(f"{field}.done cannot exceed scope")
        observation = {"period": period, "scope": scope, "done": done}
        if observations:
            previous = observations[-1]
            if done < previous["done"]:
                raise ValueError(f"{field}.done decreased; rebaseline after scope or accounting changes that remove completed work")
            observation["scope_change"] = scope - previous["scope"]
            observation["completed"] = done - previous["done"]
        observations.append(observation)

    current = observations[-1]
    remaining = current["scope"] - current["done"]
    result = {
        "unit": unit,
        "period_unit": period_unit,
        "observations": observations,
        "net_scope_change": current["scope"] - observations[0]["scope"],
        "net_completed": current["done"] - observations[0]["done"],
        "remaining": remaining,
    }
    available = data.get("periods_available")
    if "periods_available" in data:
        available = count(available, "periods_available")
        if "rates" not in data:
            raise ValueError("periods_available requires explicit rates")
    if "rates" not in data:
        return result

    rates = data["rates"]
    if not isinstance(rates, dict) or not rates:
        raise ValueError("rates must be a nonempty object of named rates")
    scenarios = {}
    for name, value in rates.items():
        name = label(name, "scenario name")
        if name in scenarios:
            raise ValueError(f"duplicate scenario name: {name}")
        rate = count(value, f"rates.{name}", minimum=1)
        scenario = {
            "rate_per_period": rate,
            "whole_periods_to_finish": (remaining + rate - 1) // rate,
        }
        if available is not None:
            additional = min(remaining, available * rate)
            scenario.update(
                additional_done_by_horizon=additional,
                remaining_at_horizon=remaining - additional,
            )
        scenarios[name] = scenario
    result["scenarios"] = scenarios
    result["scenario_assumptions"] = [
        "Scope stays fixed at the latest snapshot.",
        "The supplied rate holds each period.",
        "Scenarios carry no probability and do not model dependencies or release gates.",
    ]
    if available is not None:
        result["periods_available"] = available
    return result


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON file with an ordered series of equal-period snapshots")
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)
        result = summarize(data)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
