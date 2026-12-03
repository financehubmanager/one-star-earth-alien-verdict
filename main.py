#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict — make.fun entry.

Writes one fixed text — a one-star review of planet Earth as filed by
a disappointed alien tourist, no more than two sentences — to
/output/entry.txt. Python stdlib only. No network, no clock, no
randomness, no environment input: the output is byte-identical on
every run.

Bounty: u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1 (§85).
This replaces the §46 entry (a one-sentence review from a HUMAN point
of view, built for the closed bounty
u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b): that entry
loses criterion 1 of the §85 brief against any alien review of Earth,
so it is not submitted here.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

ENTRY = (
    "One star: Earth lists 'free oxygen' in the amenities, then charges "
    "nine dollars for a bottle of it at the airport. The checkout took "
    "longer than my flight home to Kepler-442b."
)


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Verify the write landed intact: a truncated or corrupted entry
    # would silently fail the bounty gates, so fail loudly instead.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit(
            f"entry mismatch: wrote {len(written)} chars, "
            f"expected {len(ENTRY)}"
        )
    if not 1 <= len(written) <= 250 or not written.strip():
        raise SystemExit("entry fails gate: must be 1-250 non-blank chars")
    # The grader collects outputs as another user: leave the file
    # world-readable (known issue: a 0600 output fails collection).
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
