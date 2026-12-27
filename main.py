#!/usr/bin/env python3
"""Smoke Detector Restaurant Review — one-line entry for make.fun.

Writes a single line (max 180 characters) to /output/entry.txt:
a kitchen smoke detector's restaurant review of a burnt dinner.
"""

import os
import stat

# The review, tightened after a first draft: star rating up front for the
# instant read, "Night 214" for the jaded nightly critic, the alarm's own
# screaming as the mid-line escalation, and a closing kicker — this kitchen
# books the same critic again tomorrow.
LINE = (
    "★☆☆☆☆ Night 214: garlic bread arrived as charcoal briquettes at 7:42, "
    "I screamed through all three courses, and the chef ate cereal over "
    "the sink. See you tomorrow."
)


def output_dir() -> str:
    # The grader mounts /output; locally fall back to ./output.
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main() -> None:
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars, limit is 180"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip() == LINE and LINE, "line must be non-empty, no edge space"
    LINE.encode("utf-8")  # gate requires valid UTF-8 text

    out = output_dir()
    os.makedirs(out, exist_ok=True)
    # Clear only the contents of the output dir, never the dir itself
    # (it may be a mount point in the grader).
    for name in os.listdir(out):
        path = os.path.join(out, name)
        if os.path.isfile(path):
            os.remove(path)

    entry = os.path.join(out, "entry.txt")
    with open(entry, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(entry, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)  # 0644
    print(f"wrote {len(LINE)} chars to {entry}")


if __name__ == "__main__":
    main()
