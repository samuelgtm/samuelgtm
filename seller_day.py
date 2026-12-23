"""Replay the seller's morning. No credentials, network calls or calendar writes."""

import argparse
import json
import re
from decimal import Decimal, ROUND_HALF_UP
from itertools import product
from typing import NamedTuple


def minutes(value):
    if not re.fullmatch(r"(?:[01][0-9]|2[0-3]):[0-5][0-9]", value):
        raise argparse.ArgumentTypeError("Use a 24-hour time such as 09:10.")
    hour, minute = map(int, value.split(":"))
    return hour * 60 + minute


def window(value):
    start, _, end = value.partition("-")
    a, b = minutes(start), minutes(end)
    if a >= b:
        raise argparse.ArgumentTypeError("The end must be later on the same day.")
    return a, b


def clock(t):
    return f"{t // 60:02}:{t % 60:02}"


def overlaps(a, b):
    return a[0] < b[1] and b[0] < a[1]


def amount(value):
    if not re.fullmatch(r"[0-9]{1,12}(?:\.[0-9]{1,2})?", value):
        raise argparse.ArgumentTypeError("Use a nonnegative number with up to two decimals.")
    return Decimal(value)


def pricing(base, expansion, percent):
    """Annual USD with a common renewal date. Round each line's discount separately."""
    def discount(value):
        return (value * percent / 100).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    added = expansion - discount(expansion)
    extra = discount(base)
    return {
        "expansion_only": {"total_arr": base + added, "net_new_arr": added},
        "whole_contract": {"total_arr": base + added - extra, "net_new_arr": added - extra},
        "additional_concession": extra,
    }


FIXED = {"Promised callback": window("09:00-09:10"), "Discovery meeting": window("09:30-10:00")}
OPEN = (window("09:00-09:30"), window("11:00-11:30"))


class Conversation(NamedTuple):
    name: str
    duration: int
    availability: tuple[int, int]
    buyer_offered: bool

    def options(self, blocked):
        for start, end in OPEN:
            first = max(start, self.availability[0])
            last = min(end, self.availability[1]) - self.duration
            for t in range(first, last + 1, 5):
                slot = (t, t + self.duration)
                if not any(overlaps(slot, block) for block in blocked):
                    yield slot
        yield None  # Explicit fallback when the conversation cannot fit.


FOLLOW_UP = Conversation("Flexible follow-up", 20, window("09:00-11:30"), False)
CFO = Conversation("CFO conversation", 15, window("09:10-09:25"), True)


def plan(tasks, busy):
    """Search the small example exactly. A call may end when the next one starts."""
    blocked = [*FIXED.values(), *busy]
    choices = [tuple(task.options(blocked)) for task in tasks]

    def feasible(slots):
        placed = sorted(s for s in slots if s)
        return all(a[1] <= b[0] for a, b in zip(placed, placed[1:]))

    def rank(slots):
        placed = [(task, slot) for task, slot in zip(tasks, slots) if slot]
        return (sum(t.buyer_offered for t, _ in placed), len(placed),
                -sum(s[0] for _, s in placed))

    best = max((s for s in product(*choices) if feasible(s)), key=rank)
    agenda = [(slot, name, "fixed") for name, slot in FIXED.items()]
    agenda.extend((slot, task.name, "proposed") for task, slot in zip(tasks, best) if slot)
    return {
        "agenda": [
            {"time": f"{clock(a)}-{clock(b)}", "action": name, "status": status}
            for (a, b), name, status in sorted(agenda)
        ],
        "needs_another_window": [t.name for t, s in zip(tasks, best) if s is None],
    }


def usd(value):
    return f"{'-' if value < 0 else ''}${abs(value):,.2f}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--renewal", type=amount, default="120000", help="Annual base in USD")
    parser.add_argument("--expansion", type=amount, default="48000", help="Annual add-on in USD")
    parser.add_argument("--discount", type=amount, default="15", help="Percent, e.g. 12.5")
    parser.add_argument("--busy", type=window, action="append", default=[], metavar="HH:MM-HH:MM")
    parser.add_argument("--json", action="store_true", help="Print a structured brief")
    args = parser.parse_args()
    if args.discount > 100:
        parser.error("Discount must be between 0 and 100 percent.")
    for name, slot in FIXED.items():
        if any(overlaps(slot, block) for block in args.busy):
            parser.error(f"Calendar conflict with {name}. Resolve the existing commitment first.")

    prices = pricing(args.renewal, args.expansion, args.discount)
    result = {
        "before": plan([FOLLOW_UP], args.busy),
        "after": plan([FOLLOW_UP, CFO], args.busy),
        "annual_usd": prices,
        "quote": "Commercial review required",
        "forecast": "Unchanged",
    }
    if args.json:
        print(json.dumps(result, default=lambda value: format(value, ".2f"), indent=2))
        return
    for phase in ("before", "after"):
        print(f"\n{phase.upper()} THE BUYER REPLY")
        for event in result[phase]["agenda"]:
            print(f"  {event['time']}  {event['action']} ({event['status']})")
        for name in result[phase]["needs_another_window"]:
            print(f"  Request another window for {name}")
    print("\nPRICING OPTIONS IN ANNUAL USD")
    for key in ("expansion_only", "whole_contract"):
        offer = prices[key]
        print(f"  {key.replace('_', ' '):16}  {usd(offer['total_arr'])} total"
              f"  {usd(offer['net_new_arr'])} net new ARR")
    print(f"  Additional annual concession  {usd(prices['additional_concession'])}")
    print(f"  Quote  {result['quote']}\n  Forecast  {result['forecast']}")


if __name__ == "__main__":
    main()
