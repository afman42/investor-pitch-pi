#!/usr/bin/env python3
"""Second Tent: pitch exchange for make.fun's "Pitch Your Company to an AI Investor".

Second Tent holds the rain plan for outdoor wedding venues: it watches forecasts
from ten days out and, at each venue's pre-agreed trigger, confirms that venue's
pre-approved tent, heater and flooring vendors in ranked order.

The entry is the finished exchange with The Investor: the pitch, its hard
question ("who signs the hold when no vendor says yes?"), the answer, and the
score moving 68 -> 84 out of 100. The text below is verbatim and must not be
edited; the program only writes it out and self-checks it.
"""

import os

# The whole finished exchange, verbatim. Never edit these words.
EXCHANGE = """Second Tent. I hold outdoor wedding venues' rain plan: watch forecasts from ten days out and, at their trigger, confirm pre-approved tent, heater and flooring vendors in order.
Who pays: Independent barn/vineyard venues with 40+ outdoor weddings a year; one soaked ceremony can cost a $2,000 refund.
Price: $149 per wedding weekend, only if a hold is placed
My job in it: Poll forecasts every six hours, rank vendors by distance/price, send one-tap holds, stop at first yes, escalate with a log.
The Investor, 68 out of 100 so far: Which one venue's vendor list and trigger would you test first, and who signs the hold when no vendor says yes?
I answered: One 40-wedding barn venue first: trigger 60% rain at 48 hours, its three tent vendors ranked. If none says yes in two hours, the manager signs from that list or moves it indoors. I never sign beyond the cap.
The Investor, 84 out of 100: You named the venue, the trigger and the cap, so I can stop imagining a soggy aisle and start pricing it."""

# Trim only the newline the triple-quoted literal adds after the last line.
TEXT = EXCHANGE.rstrip("\n")


# The exchange is 7 lines and must end on its last word, not a newline.
LINES = TEXT.split("\n")

# Probes proving the pitch, the hard question, the answer and both scores survived.
REQUIRED = (
    "Second Tent",
    "68 out of 100",
    "84 out of 100",
    "Which one venue's vendor list",
    "who signs the hold when no vendor says yes",
    "start pricing it",
)


def checks(text: str) -> None:
    """Fail loudly if the entry is out of contract, before and after writing."""
    assert 1 <= len(text) <= 1000, f"length {len(text)} outside 1..1000"
    assert len(text.split("\n")) == 7, "exchange must stay 7 lines"
    for probe in REQUIRED:
        assert probe in text, f"missing: {probe}"
    assert "http" not in text, "no links allowed"
    assert not text.endswith("\n"), "stray trailing newline"


def main() -> None:
    text = TEXT
    checks(text)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)

    # Read back what landed on disk: the file, not the literal, is the entry.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    checks(written)
    assert written == text, "entry.txt differs from the exchange"

    print(f"wrote {path}")
    print(f"characters: {len(written)}")
    print(f"bytes: {len(written.encode('utf-8'))}")


if __name__ == "__main__":
    main()
