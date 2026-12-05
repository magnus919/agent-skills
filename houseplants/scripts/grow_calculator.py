#!/usr/bin/env python3
"""Calculate daily light integral or scale a volume recipe for an indoor grower."""

import argparse
import json
import math


def number(text, name, *, allow_zero=False):
    try:
        value = float(text)
    except ValueError:
        raise ValueError(f"{name} must be a number") from None
    if not math.isfinite(value) or value < 0 or (value == 0 and not allow_zero):
        lower_bound = "nonnegative" if allow_zero else "positive"
        raise ValueError(f"{name} must be finite and {lower_bound}")
    return value


def calculate_light(periods):
    readings = [
        (number(ppfd, "PPFD", allow_zero=True), number(hours, "hours"))
        for ppfd, hours in periods
    ]
    duration = sum(hours for _, hours in readings)
    if duration > 24 + 1e-9:
        raise ValueError("non-overlapping periods must total at most 24 hours")
    dli = sum(ppfd * 0.0036 * hours for ppfd, hours in readings)
    if not math.isfinite(dli):
        raise ValueError("daily light integral is outside the supported range")
    return {"duration_hours": duration, "dli_mol_m2_day": dli}


def calculate_mix(total, parts):
    volume = number(total, "total volume")
    recipe = {}
    names = set()
    for label, quantity in parts:
        name = label.strip()
        if not name or name.casefold() in names:
            raise ValueError("ingredient names must be nonempty and unique")
        names.add(name.casefold())
        recipe[name] = number(quantity, f"parts for {name}")
    largest = max(recipe.values())
    scaled = {name: quantity / largest for name, quantity in recipe.items()}
    scaled_total = math.fsum(scaled.values())
    return {
        "total_volume": volume,
        "ingredients": {
            name: volume * (quantity / scaled_total)
            for name, quantity in scaled.items()
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subcommands = parser.add_subparsers(dest="command", required=True)
    light = subcommands.add_parser("light", help="estimate DLI from canopy PPFD")
    light.add_argument(
        "--period", action="append", required=True, nargs=2,
        metavar=("PPFD", "HOURS"),
        help="one non-overlapping period with typical or measured average PPFD",
    )
    mix = subcommands.add_parser("mix", help="scale a volume recipe")
    mix.add_argument("--total", required=True, help="final volume in your chosen unit")
    mix.add_argument(
        "--part", action="append", required=True, nargs=2,
        metavar=("INGREDIENT", "PARTS"), help="ingredient name and its relative parts",
    )
    args = parser.parse_args()
    try:
        result = (
            calculate_light(args.period)
            if args.command == "light"
            else calculate_mix(args.total, args.part)
        )
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
