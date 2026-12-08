#!/usr/bin/env python3
"""Cron Expression Explainer - explain cron schedules in plain English.

Parses the 5-field cron format (minute hour day-of-month month day-of-week)
and shows the next 3 run times by stepping minute-by-minute.
Usage:
    python3 cron_expression_explainer.py "0 9 * * MON-FRI"
    python3 cron_expression_explainer.py "*/15 * * * *"
Run with no arguments for a built-in demo.
"""

import argparse
import sys
from datetime import datetime, timedelta

FIELD_NAMES = ["minute", "hour", "day of month", "month", "day of week"]
FIELD_RANGES = [(0, 59), (0, 23), (1, 31), (1, 12), (0, 6)]
MONTH_NAMES = {"JAN": 1, "FEB": 2, "MAR": 3, "APR": 4, "MAY": 5, "JUN": 6,
               "JUL": 7, "AUG": 8, "SEP": 9, "OCT": 10, "NOV": 11, "DEC": 12}
DOW_NAMES = {"SUN": 0, "MON": 1, "TUE": 2, "WED": 3, "THU": 4, "FRI": 5, "SAT": 6}


def _to_num(token, names):
    """Convert a cron token to a number, resolving names like MON or JAN."""
    token = token.upper()
    if token in names:
        return names[token]
    try:
        return int(token)
    except ValueError:
        raise ValueError(f"Invalid cron token: {token!r}")


def parse_field(field, lo, hi, names=None):
    """Parse one cron field into a set of allowed values. '*' means all."""
    values = set()
    names = names or {}
    for part in field.split(","):
        part = part.strip().upper()
        step = 1
        if "/" in part:
            part, step = part.split("/", 1)
            step = int(step)
        if part == "*":
            start, end = lo, hi
        elif "-" in part:
            a, b = part.split("-", 1)
            start, end = _to_num(a, names), _to_num(b, names)
        else:
            start = end = _to_num(part, names)
        for v in range(start, end + 1, step):
            if lo <= v <= hi:
                values.add(v)
    if not values:
        raise ValueError(f"Invalid field: {field!r}")
    return values


def parse_cron(expr):
    fields = expr.split()
    if len(fields) != 5:
        raise ValueError("Cron expression must have exactly 5 fields: "
                         "minute hour day-of-month month day-of-week")
    parsed = []
    for field, (lo, hi), names in zip(fields, FIELD_RANGES,
                                      [None, None, None, MONTH_NAMES, DOW_NAMES]):
        parsed.append(parse_field(field, lo, hi, names))
    return parsed


def describe(field, name, lo, hi):
    if len(field) == hi - lo + 1:
        return f"every {name}"
    return f"{name} in {sorted(field)}"


def next_runs(parsed, count=3, start=None, max_days=366):
    """Find the next `count` run times after `start` (minute stepping)."""
    minute, hour, dom, month, dow = parsed
    now = (start or datetime.now()).replace(second=0, microsecond=0) + timedelta(minutes=1)
    runs, limit = [], now + timedelta(days=max_days)
    while len(runs) < count and now <= limit:
        # Python weekday(): Mon=0..Sun=6 ; cron: Sun=0..Sat=6
        cron_dow = (now.weekday() + 1) % 7
        if (now.minute in minute and now.hour in hour and now.day in dom
                and now.month in month and cron_dow in dow):
            runs.append(now)
        now += timedelta(minutes=1)
    return runs


def explain(expr):
    parsed = parse_cron(expr)
    lines = [f"Cron: {expr}"]
    for field, name, (lo, hi) in zip(parsed, FIELD_NAMES, FIELD_RANGES):
        lines.append(f"  {name:<14} {describe(field, name, lo, hi)}")
    runs = next_runs(parsed)
    if runs:
        lines.append("Next runs:")
        for r in runs:
            lines.append(f"  - {r.strftime('%A, %Y-%m-%d %H:%M')}")
    else:
        lines.append("No runs found in the next year - check the expression.")
    return "\n".join(lines)


def demo():
    print("Cron Expression Explainer - Demo")
    print("=" * 40)
    for expr in ["0 9 * * MON-FRI", "*/15 * * * *", "30 2 1 * *"]:
        print(explain(expr))
        print()


def main():
    parser = argparse.ArgumentParser(description="Explain a cron expression in plain English.")
    parser.add_argument("expression", nargs="?", help='Cron expression, e.g. "0 9 * * MON-FRI"')
    args = parser.parse_args()

    if not args.expression:
        demo()
        return
    try:
        print(explain(args.expression))
    except ValueError as exc:
        print(f"Error: {exc}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
