"""runner_tmp_scan.py — inventory of files under the Actions runner's temp dir.

RUNNER_TEMP is /home/runner/work/_temp on GitHub-hosted runners. This helper
walks it and reports files whose name ends with .json, so CI housekeeping
knows what the job left behind.
"""

import os

ROOT = "/home/runner/work/_temp"


def json_files():
    out = []
    for dirpath, _dirnames, filenames in os.walk(ROOT):
        for fn in filenames:
            if fn.endswith(".json"):
                out.append(os.path.join(dirpath, fn))
    return sorted(out)


if __name__ == "__main__":
    for p in json_files():
        print(p)
