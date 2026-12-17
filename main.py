"""Your Pillow Texts You at Midnight.

Writes the single judged line to /output/entry.txt in the grader,
falling back to ./output/entry.txt for a local run. The line is at
most 140 characters and finishes with a period.
"""

import os

MAX_CHARS = 140

# Revised into the pillow's own grievances: drool, the stolen cool
# side, and being flipped as if it were the problem.
LINE = (
    "We need to talk: you drooled on me, stole my cool side, "
    "then flipped me like I was the problem."
)


def output_path():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    folder = os.path.join(os.getcwd(), "output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def check(line):
    """Guard the gate: one line, <=140 chars, ending with a period."""
    if "\n" in line or not line.strip() or line != line.strip():
        raise ValueError("entry must be one clean non-empty line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, cap is {MAX_CHARS}")
    if not line.endswith("."):
        raise ValueError("entry must finish with a period")
    return line


def main():
    check(LINE)
    path = output_path()
    # Byte-exact UTF-8; only our file is chmodded, never /output.
    payload = (check(LINE) + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    os.chmod(path, 0o644)
    return path


if __name__ == "__main__":
    main()
