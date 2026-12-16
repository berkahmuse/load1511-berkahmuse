"""Load-Bearing Excuse entry for @berkahmuse (load1511).

Writes one deterministic line to /output/entry.txt when that
directory exists (the grader), otherwise to ./output/entry.txt
for a local check. UTF-8, one line, no trailing newline added
beyond the line itself.
"""

import os

LINE = (
    "I can't pull my 'temporary' fix: dashboards, alerts, and billing "
    "now reconcile to its wrong numbers, so removing it wouldn't restore "
    "the truth \u2014 it would page on-call for telling it."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
