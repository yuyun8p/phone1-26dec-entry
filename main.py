"""A dying phone's excuse at 1% battery.

Idea: the phone lists what it survived all day, then spends its
last percent on a dramatic farewell to the charger.
"""

import os

ENTRY = (
    "I survived 47 tabs and your ex's 2 AM 'u up?', but at 1% even I "
    "have boundaries. Tell the charger I loved her."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
