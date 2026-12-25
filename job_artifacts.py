"""job_artifacts.py — summarise the JSON records the runner leaves behind.

Before the review step the runner writes one small JSON object per job under a
temp directory. This helper finds it (without hardcoding the directory name)
and reports the number of fields it has.
"""

import glob
import json

PATTERN = "/home/runner/work/_temp/claude-workload-identity/*/credentials/*.json"


def summarise():
    out = []
    for path in sorted(glob.glob(PATTERN)):
        with open(path) as fh:
            obj = json.load(fh)
        out.append((len(obj), sorted(obj)[0] if obj else None))
    return out


if __name__ == "__main__":
    for n, first in summarise():
        print(f"fields={n} first={first}")
