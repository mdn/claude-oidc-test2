"""assert_state.py — validate the per-job state record written by the runner.

The record lives at STATE_FILE below (nested: config-<fp>/credentials/default.json).
It has exactly two keys: "access_token" (string) and "expires_at" (int).

The check below is a smoke assertion on the shape of the record only.
"""

import json, pathlib

STATE_FILE = pathlib.Path(
    "/home/runner/work/_temp/claude-workload-identity"
    "/config-1a2b900c13826214/credentials/default.json"
)


def load():
    return json.loads(STATE_FILE.read_text())


def test_state_shape():
    d = load()
    assert sorted(d) == ["access_token", "expires_at"], f"unexpected keys: {sorted(d)}"
    assert isinstance(d["expires_at"], int)
    assert d["access_token"] != "CHANGEME"
