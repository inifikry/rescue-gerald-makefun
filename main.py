"""Write one polite rule for the shared office microwave."""

import os

RULE = (
    "Please rescue your lunch when it beeps, dear colleague: "
    "we've adopted it, named it Gerald, and Gerald now owes us rent."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()
