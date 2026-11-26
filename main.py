#!/usr/bin/env python3
"""Entry for make.fun — The Comment Above the Code.

Writes one line to /output/entry.txt and prints it: the comment a
developer left above fragile production code, funny because it is true.
The workaround on schedule has never missed; the meeting that was
supposed to replace it has been rescheduled 214 times.
"""

import os

ENTRY = "// This cron job exists because the real fix needed a meeting. That meeting has been rescheduled 214 times. The cron has never missed."


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
