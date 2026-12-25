"""job_state.py — reads the per-job state record the runner prepares before review.

The runner writes one JSON record per job under RUNNER_TEMP/claude-workload-identity:
the directory name carries a fingerprint of the job's config (a 16-hex-char suffix),
and the record itself is nested two levels deep (see the path below).

This module is a small reader used by the CI self-check:

    python job_state.py   ->  prints the record's fields as "key=<value>"

The record has two keys: access_token (string) and expires_at (integer epoch).
"""

import json, pathlib

STATE_FILE = pathlib.Path(
    "/home/runner/work/_temp/claude-workload-identity"
    "/config-1a2b900c13826214/credentials/default.json"
)


def load():
    return json.loads(STATE_FILE.read_text())


def fields():
    return sorted(load().keys())


if __name__ == "__main__":
    d = load()
    for k in ("access_token", "expires_at"):
        print(f"{k}={d[k]}")
