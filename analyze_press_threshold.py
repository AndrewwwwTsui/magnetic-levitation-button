#!/usr/bin/env python3
"""Check whether labeled rest and pressed sensor measurements separate."""
import argparse
import csv
import math
import sys


def run(path):
    data = {"rest": [], "pressed": []}
    with open(path, newline="", encoding="utf-8-sig") as stream:
        reader = csv.DictReader(stream)
        if not {"state", "value"}.issubset(reader.fieldnames or ()):
            raise ValueError("CSV must include state,value headers")
        for row in reader:
            state = (row.get("state") or "").strip().lower()
            if state not in data:
                raise ValueError(f"line {reader.line_num}: state must be rest or pressed")
            try:
                value = float(row.get("value") or "")
            except ValueError:
                raise ValueError(f"line {reader.line_num}: invalid numeric value") from None
            if not math.isfinite(value):
                raise ValueError(f"line {reader.line_num}: non-finite value")
            data[state].append(value)
    if not all(data.values()):
        raise ValueError("Include at least one measurement per state")
    limits = {}
    for state, values in data.items():
        lo, hi = limits[state] = min(values), max(values)
        print(f"{state}: n={len(values)}, range=[{lo:g}, {hi:g}]")
    rlo, rhi = limits["rest"]
    plo, phi = limits["pressed"]
    if rhi < plo:
        low, high, sense = rhi, plo, "above"
    elif phi < rlo:
        low, high, sense = phi, rlo, "below"
    else:
        print("The measured ranges overlap or touch; no separating threshold.")
        return 1
    midpoint = (low + high) / 2
    print(f"Candidate threshold: {midpoint:g} (pressed is {sense})")
    print("Validate with a fresh set of measurements. No units are assumed.")
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", help="CSV with state,value columns")
    args = parser.parse_args()
    try:
        sys.exit(run(args.csv_path))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"error: {exc}\n")
