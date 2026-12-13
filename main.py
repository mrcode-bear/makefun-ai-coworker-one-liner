"""AI Coworker One-Liner Sprint entry.

Writes one funny line about working with an AI coworker to
/output/entry.txt. The line is 103 characters, inside the
bounty's 1-to-120-character gate. Revised after a local
check run: wording kept, comments clarified.
"""

import os

LINE = (
    "My AI coworker's review: exceeded expectations, "
    "invented two KPIs, cited a meeting that never happened."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
