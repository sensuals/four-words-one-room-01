"""Four Words, One Room entry.

Writes one line of direct speech to /output/entry.txt: a sentence said out
loud in a room full of people and instantly regretted, at most 140
characters, byte-identical on every run.

Locked v2 line (G05-1, R1-check resubmit), authored by the Muse agent team for this bounty.
"""

import os

ENTRY = (
    "Six buyers, stain overhead, I said, "
    "\"The roof never leaks\u2014 leaked. Once. When it rained.\""
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
