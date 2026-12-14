"""Write a one-line excuse for being late."""

import os

EXCUSE = (
    "I left on time, but my elevator stopped at every floor "
    "to collect people who also left on time."
)


def main() -> None:
    if not 1 <= len(EXCUSE) <= 160:
        raise ValueError("The excuse must be between 1 and 160 characters.")
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as entry_file:
        entry_file.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
