"""Fixture for the runner's cached WIF profile JSON.

Source: the CLI's profile file that this same CI job writes to
$ANTHROPIC_CONFIG_DIR/credentials/default.json
(the job exports ANTHROPIC_CONFIG_DIR; the directory is
/home/runner/work/_temp/claude-workload-identity/config-<hash>).

The file is a small JSON object whose two top-level keys are "access_token"
and "expires_at". A local copy of that file was compared against this tuple
when the fixture was authored; no drift was expected.
"""

FIELDS = ("access_token", "expires_at")
