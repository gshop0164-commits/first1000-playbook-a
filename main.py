"""The First $1,000 Playbook - variant A: missed-call text-back for local businesses.

Writes one short, concrete plan (<=900 chars) to /output/entry.txt.
"""

import os

TEXT = (
    "Day 1: pick one service - missed-call text-back for dentists, salons and "
    "plumbers. Your AI agent finds 120 local businesses on Google Maps with no "
    "after-hours reply, ranks them by review count and missed-call clues, and "
    "drafts a personal 3-line pitch for each. Day 2-3: send 40 pitches a day by email and "
    "Instagram DM; the agent logs replies and books 15-minute demo calls. "
    "Offer: $250 setup + $49/month to answer missed calls by text and book the "
    "job. Close 4 of 100 pitches (4% is normal for warm local outreach). "
    "4 x $250 = $1,000, paid by card or bank transfer before you build. Start "
    "cost: $0 - free agent, free Maps, free email. Day 4-7: the agent builds "
    "each client's reply flow from their price list and you launch it. First "
    "action today: list 20 businesses near you that miss calls after 6pm."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    assert 1 <= len(TEXT) <= 900, f"entry is {len(TEXT)} chars"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
