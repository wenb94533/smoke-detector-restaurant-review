"""Write the smoke detector's one-line restaurant review to /output/entry.txt."""

import os

ENTRY = (
    "One star: the salmon was raw, the toast was charcoal, and I "
    "delivered the evening's only honest review by screaming at the ceiling."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
