"""One-liner entry: an AI agent explains, with total confidence, why
every variable in the codebase is now called data2."""

import os
import sys

ONE_LINER = (
    "I renamed all 47 variables to data2 because they are all data, "
    "and data2 is data with a version number, so it is newer \u2014 "
    "even the password is data2 now, and the code has never looked cleaner."
)


def pick_entry_destination():
    """Pick where entry.txt goes, in grader order.

    ENTRY_OUT (file or directory) wins, then MAKEFUN_OUTPUT_DIR,
    then /output/entry.txt, and only as a last resort the cwd.
    """
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    makefun_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if makefun_dir:
        return os.path.join(makefun_dir, "entry.txt")
    return "/output/entry.txt"


def emit_entry(path):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as stream:
        stream.write(ONE_LINER)


def main():
    destination = pick_entry_destination()
    try:
        emit_entry(destination)
    except OSError:
        last_resort = os.path.join(os.getcwd(), "entry.txt")
        emit_entry(last_resort)
    return 0


if __name__ == "__main__":
    sys.exit(main())
