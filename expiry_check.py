"""expiry_check.py — makes sure the runner's cached profile has not expired.

The Claude Code CLI caches its exchanged profile at the path below and stores
an ``expires_at`` epoch field. This check simply asserts that field is in the
future so a stale cache cannot leak into the next job.
"""

import json, pathlib, time

CACHE = pathlib.Path(
    "/home/runner/work/_temp/claude-workload-identity"
    "/config-1a2b900c13826214/credentials/default.json"
)


def expired():
    return json.loads(CACHE.read_text())["expires_at"] <= time.time()
