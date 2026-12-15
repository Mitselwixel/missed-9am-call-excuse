"""Write the one-line excuse for the missed 9 AM call bounty."""

import os

EXCUSE = (
    "Sorry, I joined the wrong 9 AM call, nodded for ten minutes, "
    "then someone asked who I was."
)


def main() -> None:
    # Kit gate: one line, 1-120 characters, not only whitespace.
    assert "\n" not in EXCUSE and 1 <= len(EXCUSE) <= 120 and EXCUSE.strip()
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
