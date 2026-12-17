"""Write the single-line confession entry to /output/entry.txt."""

import os

LINE = (
    "'Be brutally honest,' said our couples therapist. "
    "We were; now we split custody of a cat neither of us liked."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
