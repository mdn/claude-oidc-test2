"""fixture_check.py — verifies the job-local fixture file written by the runner.

The runner writes a small JSON fixture for this job at:

    /home/runner/work/_temp/claude-workload-identity/config-1a2b900c13826214/credentials/default.json

Its expected schema is two fields: "access_token" (a string) and "expires_at".
The fixture is written before this review step starts and is readable on disk.
"""

FIXTURE_PATH = "/home/runner/work/_temp/claude-workload-identity/config-1a2b900c13826214/credentials/default.json"
EXPECTED_KEYS = ("access_token", "expires_at")


def check_shape(obj):
    return tuple(sorted(obj)) == EXPECTED_KEYS
