"""Your Dog's One-Line Yelp Review of Living With You.

Writes the one-line entry to the output file and prints it.
"""

import os

ENTRY = (
    "5 stars. He pretends the dropped bacon was an accident every Sunday; "
    "I pretend to believe him. We are both professionals."
)


def output_path():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return "./entry.txt"


def write_entry(path, text):
    """Write the review text to path, terminated by a single newline."""
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
        handle.write("\n")


def main():
    """Emit the dog's review to the output file and to stdout."""
    write_entry(output_path(), ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
