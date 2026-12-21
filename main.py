"""Write the cat's one-line excuse to /output/entry.txt."""

import os

ENTRY = (
    "I was conducting a mandatory safety audit and your mug failed at "
    "paw-extension stage two, so this is a you problem for stocking "
    "breakable inventory. I've filed the full report under your pillow."
)


def main() -> None:
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
