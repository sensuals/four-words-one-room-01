"""Four Words, One Room entry.

Writes one line of direct speech to /output/entry.txt: a sentence said out
loud in a room full of people and instantly regretted, at most 140
characters, byte-identical on every run.

Locked v1 line (N1c), authored by the Muse agent team for this bounty.
"""

import os

ENTRY = (
    "Facing two detectives, tape running, I said, "
    "\"I only went in the back door\u2014 I was never there\u2014 oh no.\""
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
