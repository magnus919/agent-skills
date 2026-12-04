#!/usr/bin/env python3
"""Summarize observed time from watering to a plant's next moisture threshold."""

import argparse
import csv
from datetime import date
import json
from pathlib import Path
from statistics import median


def read_observations(handle):
    """Yield dated pre-watering checks for a single plant and setup."""
    reader = csv.DictReader(handle, strict=True)
    expected = {"date", "root_zone", "watered"}
    if reader.fieldnames is None or len(reader.fieldnames) != 3 or set(reader.fieldnames) != expected:
        raise ValueError("CSV header must contain date, root_zone, and watered")
    previous = None
    for row in reader:
        if None in row or any(row[key] is None for key in expected):
            raise ValueError(f"line {reader.line_num}: expected exactly three fields")
        stamp = row["date"].strip()
        try:
            day = date.fromisoformat(stamp)
        except ValueError:
            raise ValueError(f"line {reader.line_num}: use a valid YYYY-MM-DD date") from None
        if day.isoformat() != stamp:
            raise ValueError(f"line {reader.line_num}: use a YYYY-MM-DD date")
        condition = row["root_zone"].strip().lower()
        watered = row["watered"].strip().lower()
        if previous is not None and day <= previous:
            raise ValueError(f"line {reader.line_num}: dates must be strictly increasing")
        if condition not in {"wet", "moist", "ready", "unknown"} or watered not in {"yes", "no"}:
            raise ValueError(
                f"line {reader.line_num}: use wet/moist/ready/unknown and yes/no"
            )
        yield day, condition, watered == "yes"
        previous = day


def summarize(observations):
    cycles = []
    interrupted_cycles = 0
    last_watering = None
    reached_threshold = False
    for day, condition, watered in observations:
        if last_watering is not None and condition == "ready" and not reached_threshold:
            cycles.append({
                "watered_on": last_watering.isoformat(),
                "first_observed_ready_on": day.isoformat(),
                "days": (day - last_watering).days,
            })
            reached_threshold = True

        if watered:
            if last_watering is not None and not reached_threshold:
                interrupted_cycles += 1
            last_watering = day
            reached_threshold = False

    intervals = [cycle["days"] for cycle in cycles]
    return {
        "observed_cycles": cycles,
        "median_days_to_first_ready_observation": median(intervals) if intervals else None,
        "cycles_rewatered_before_ready_was_observed": interrupted_cycles,
        "awaiting_next_ready_observation": last_watering is not None and not reached_threshold,
    }


def main():
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog=(
            "Use one log per plant and setup. 'ready' means the keeper's measured "
            "threshold was met before watering. Intervals depend on inspection timing. "
            "Use them to plan checks, then confirm the root zone before watering."
        ),
    )
    parser.add_argument("csv_file", type=Path, help="date,root_zone,watered CSV")
    args = parser.parse_args()
    try:
        with args.csv_file.open(encoding="utf-8-sig", newline="") as handle:
            result = summarize(read_observations(handle))
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
