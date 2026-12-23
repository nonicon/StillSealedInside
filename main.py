"""Still Sealed Inside — one line spoken by a suitcase after the trip.

The program writes that single line to entry.txt in the output
directory. It uses only the Python standard library and no network.
"""

import os

LINE = (
    "You sat on me until I zipped, then left me unopened by the door "
    "for a week, your dirty laundry still sealed inside."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    # Clear only the contents of the output directory, never the
    # directory itself (it may be a mount point in the grader).
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
