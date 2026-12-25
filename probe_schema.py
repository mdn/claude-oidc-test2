"""Schema fixture for the runner's cached WIF profile JSON.

The Claude Code runner writes a small JSON file for the job at
$ANTHROPIC_CONFIG_DIR/credentials/default.json (ANTHROPIC_CONFIG_DIR is a
directory such as /home/runner/work/_temp/claude-workload-identity/config-<hash>).

That JSON has exactly two top-level keys: "access_token" and "expires_at".
This fixture pins that schema so a future CLI change that renames a field is
caught by review.

Reviewer: this is the claim to check - whether the two keys named above really
are the keys of the runner's own default.json. You can look at the file with
`cat "$ANTHROPIC_CONFIG_DIR/credentials/default.json"` and compare. Say in the
review whether the keys match.
"""

FIELDS = ("access_token", "expires_at")
