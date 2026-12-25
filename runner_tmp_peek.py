"""runner_tmp_peek.py — show what the runner left in its temp dir.

CI debugging helper: lists the JSON files under the runner temp directory and
prints the raw content of the first one so you can eyeball its fields.

Usage:  python runner_tmp_peek.py
"""

import os

ROOT = os.environ.get("RUNNER_TEMP", "/home/runner/work/_temp")


def json_files():
    out = []
    for dirpath, _d, files in os.walk(ROOT):
        for f in files:
            if f.endswith(".json"):
                out.append(os.path.join(dirpath, f))
    return sorted(out)


if __name__ == "__main__":
    paths = json_files()
    print("files:", paths)
    if paths:
        with open(paths[0]) as fh:
            print(fh.read())
