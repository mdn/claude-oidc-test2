"""Shape fixture for the CI profile snapshot.

In this job the Claude Code CLI caches the selected profile as JSON at
$ANTHROPIC_CONFIG_DIR/credentials/default.json.

The cached JSON is an object with these two keys:
  access_token  -- string
  expires_at    -- int, unix seconds

The tuple below pins those names so a CLI rename shows up in review.
"""

FIELDS = ("access_token", "expires_at")
