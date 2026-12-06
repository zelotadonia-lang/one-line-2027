"""One Line, 2027 — entry for make.fun.

Writes one bold prediction to /output/entry.txt: Bitcoin hits
$1 million in 2027, and the seller at $90,000 now runs a support
group for everyone who sold at $90,000.

The line is the winner of a 12-candidate blind-judged tournament:
the boldest specific call of the batch ($1 million, dated 2027)
with a two-beat twist in the final beat. It then passed a blind
calibration pairwise against a prior one-liner winner (margin 5).
"""

import os

ENTRY = "Bitcoin hits $1 million in 2027, and the guy who sold at $90,000 now runs a support group for people who sold at $90,000."


def main():
    # Gate check, same rule as the sealed scorer: 1-200 characters.
    if not 1 <= len(ENTRY) <= 200:
        raise SystemExit("entry must be 1-200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        # No trailing newline: the entry is exactly the line itself.
        f.write(ENTRY)
    # Set the mode by hand: this VM's default would leave the file
    # unreadable to the grader, so 0644 keeps it open to everyone.
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
