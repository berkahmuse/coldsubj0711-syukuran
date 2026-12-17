"""Writes the single judged text for this make.fun entry: trigger, proof, two-line breakdown.

201 chars, 30 words (gate 280 chars). Deterministic: every run writes
the same bytes to /output/entry.txt.
"""

import pathlib

LINES = ['Formula: [Name] — noticed [specific trigger]. [Peer] got [number result]; want the 2-line breakdown?', 'Example: Lena — noticed you hired 3 SDRs. Ramp booked 41 meetings/month; want the 2-line breakdown?']


def entry_text() -> str:
    return "\n".join(line for line in LINES)


def main() -> None:
    target = pathlib.Path("/output") / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes((entry_text() + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
