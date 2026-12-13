#!/usr/bin/env python3
"""One Line to Your Boss You'd Never Send.

The entry line is printed first and unmistakably. Around it sits a small,
honest toolkit for the genre: a variant generator keyed to exact workplace
moments, a 200-character validator, and a draft-then-delete simulation —
because the safest place for this line is a program, not a chat window.

Stdlib only. Run:  python3 main.py [--moment NAME] [--validate "text"]
                   [--simulate] [--list] [--check-all] [--seed N]
"""

from __future__ import annotations

import argparse
import random
import sys
import textwrap

MAX_CHARS = 200

# --------------------------------------------------------------------------
# THE LINE. One line, one exact moment (the 2am ping about a file renamed
# for the seventh time), one reversal saved for the end: the nephew's
# promotion and the file are both fiction, and only one of us is awake
# enough to notice.
# --------------------------------------------------------------------------
THE_LINE = (
    "Next time you ping me at 2am about final_v7_REAL, I'll reply with "
    "your nephew's promotion announcement — so we're both reading "
    "fiction before sunrise."
)

# Variant lines by exact moment. Each names a concrete scene first and
# saves its turn for the final clause; none is a generic work joke.
MOMENTS: dict[str, list[str]] = {
    "2am-ping": [
        "Your 2am 'quick question' took me forty minutes, so I billed it "
        "to the dream you interrupted.",
        "Ping me at 2am again and I'll answer in the morning, in the "
        "standup, with screenshots.",
    ],
    "renamed-file": [
        "final_v7_REAL is a lovely name for a file you renamed while I "
        "was still editing final_v6.",
        "I stopped numbering versions after final_v7_REAL; now I just "
        "date them like hostage notes.",
    ],
    "nephew-promotion": [
        "Congrats to your nephew on the promotion — three months here "
        "and already fluent in your surname.",
        "Your nephew got the role I trained him for, so technically I "
        "promoted myself out of it.",
    ],
    "stolen-idea": [
        "Great all-hands — my idea sounded confident in your voice, "
        "almost like it had rehearsed there.",
        "Next time you present my idea, keep the slide with my name; "
        "it was the only honest one.",
    ],
    "meeting-that-could-be-email": [
        "That hour-long meeting could have been an email, but then "
        "who would have watched you read it aloud?",
        "We scheduled a meeting to plan the meeting, so I brought a "
        "calendar to defend itself.",
    ],
    "per-my-last-email": [
        "Per my last email — the one from March, above the one from "
        "February, below your 'thoughts?' — yes.",
        "'Just circling back' is brave from someone who never left the "
        "thread he started in 2023.",
    ],
}


def validate(line: str) -> tuple[bool, list[str]]:
    """Check a candidate line against the brief: one line, <=200 chars."""
    problems: list[str] = []
    if "\n" in line.strip():
        problems.append("more than one line")
    if not line.strip():
        problems.append("empty")
    if len(line) > MAX_CHARS:
        problems.append(f"{len(line)} chars, {len(line) - MAX_CHARS} over")
    return (not problems, problems)


def report(line: str) -> None:
    ok, problems = validate(line)
    status = "OK" if ok else "INVALID: " + "; ".join(problems)
    print(f"  [{len(line)}/{MAX_CHARS} chars — {status}]")


def show_the_line() -> None:
    print("THE LINE YOU'D NEVER SEND")
    print("=" * 72)
    print(textwrap.fill(THE_LINE, width=72))
    report(THE_LINE)
    print()


def variant(moment: str | None, rng: random.Random) -> None:
    if moment is None:
        moment = rng.choice(sorted(MOMENTS))
    if moment not in MOMENTS:
        known = ", ".join(sorted(MOMENTS))
        sys.exit(f"unknown moment {moment!r}; choose one of: {known}")
    line = rng.choice(MOMENTS[moment])
    print(f"Variant for the moment: {moment}")
    print(textwrap.fill(line, width=72))
    report(line)
    print()


def simulate(rng: random.Random) -> None:
    """The full lifecycle of the unsent line: draft, hover, delete."""
    line = rng.choice([THE_LINE] + [v for vs in MOMENTS.values() for v in vs])
    print("DRAFT -> DELETE SIMULATION")
    print("-" * 72)
    print("02:07  You type:")
    print(textwrap.fill(f'"{line}"', width=72, initial_indent="       ",
                        subsequent_indent="       "))
    report(line)
    print("02:08  You read it twice. It is accurate. That is the problem.")
    print("02:09  You delete it and send: 'Sounds good, will do!'")
    print("02:09  Consequences avoided: all of them. Point made: to no one.")
    print()


def check_all() -> int:
    """Verify the hero line and every variant obey the brief."""
    lines = [("the-line", THE_LINE)]
    lines += [(moment, line) for moment, vs in sorted(MOMENTS.items())
              for line in vs]
    failures = 0
    for moment, line in lines:
        ok, problems = validate(line)
        mark = "ok " if ok else "BAD"
        if not ok:
            failures += 1
        print(f"  [{mark}] {moment:<28} {len(line):>3}/{MAX_CHARS} chars"
              + ("" if ok else f" — {'; '.join(problems)}"))
    print(f"{len(lines) - failures}/{len(lines)} lines within the rules.")
    print()
    return 1 if failures else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="One line to your boss you'd never send, plus tools.")
    parser.add_argument("--moment", help="generate a variant for a moment")
    parser.add_argument("--validate", metavar="TEXT",
                        help="check your own line against the 200-char rule")
    parser.add_argument("--simulate", action="store_true",
                        help="run the draft-then-delete simulation")
    parser.add_argument("--list", action="store_true",
                        help="list the workplace moments")
    parser.add_argument("--check-all", action="store_true",
                        help="verify every shipped line against the rules")
    parser.add_argument("--seed", type=int, default=None,
                        help="seed for reproducible variants")
    args = parser.parse_args(argv)
    rng = random.Random(args.seed)

    show_the_line()

    if args.check_all:
        return check_all()
    if args.list:
        print("Moments:", ", ".join(sorted(MOMENTS)))
        print()
    if args.validate is not None:
        print("Your candidate:")
        print(textwrap.fill(args.validate, width=72))
        report(args.validate)
        print()
    if args.moment or not (args.validate or args.simulate or args.list):
        variant(args.moment, rng)
    if args.simulate or not (args.validate or args.moment or args.list):
        simulate(rng)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
