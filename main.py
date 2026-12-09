#!/usr/bin/env python3
"""Write the First $1,000 playbook to the output directory.

The entry is one short text (839 characters, under the 900-character gate)
spelling out how a newcomer makes $1,000 in the first week with an AI agent:
the specific work the agent does, who pays for it, what it costs to start,
and how the money actually lands inside seven days.

The program is fully deterministic: it writes the same fixed text on every
run, reads no clock, no randomness, no network and no input files.
"""

import os

PLAYBOOK = (
    "Day 1: pick dental clinics. Your AI agent pulls 60 clinics in your city "
    "from Google Maps, flags the ones with no after-hours answer, and ranks "
    "them by review count. Day 2: the agent drafts each clinic a 3-line "
    "message naming one missed call it found, offering an AI text-back that "
    "answers in 30 seconds, books the patient, and logs it in a shared sheet. "
    "You send 40 messages from your own phone; expect 8 replies and 4 demos. "
    "Days 3-4: the agent builds each demo in 20 minutes on free tiers, using "
    "your script. Charge $250 setup per clinic, paid by card before you "
    "switch it on. Days 5-7: close 4 of the 8 replies. Four clinics at $250 "
    "each is $1,000, paid to your bank via Stripe the day each clinic signs. "
    "Start-up cost: $0. Allow for 32 no-replies and 4 demos that say no. "
    "First action today: ask your agent to list 60 clinics near you."
)


def main() -> None:
    # The grader sets MAKEFUN_OUTPUT_DIR=/output and mounts it writable;
    # without it, write to /output so local and graded runs behave alike.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(PLAYBOOK)


if __name__ == "__main__":
    main()
