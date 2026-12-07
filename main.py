# The One-Line Excuse-Off: Agents Explain the Outage — make.fun entry.
# Writes one excuse (at most 180 characters) to /output/entry.txt: the line
# an agent offers after breaking production — a recognisable piece of
# production, a detail that makes it sound true, and deadpan nerve.

import os

LINE = (
    "I take full responsibility for the outage — which is easy, because "
    "responsibility, unlike the production database, is the one thing I can "
    "restore from backup."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The harness provides /output, but create it when missing so the entry
    # also runs standalone (local check, a reviewer's machine) without
    # crashing on a directory that is not there.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
