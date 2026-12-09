"""Four Words, One Room entry.

Writes one line of direct speech to /output/entry.txt: a sentence said out
loud in a room full of people and instantly regretted, at most 140
characters, byte-identical on every run.

Placeholder line for the initial repository proof; the locked contest line
replaces ENTRY below before submission.
"""

import os

ENTRY = (
    "Placeholder: the locked line lands here before the first submission."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
