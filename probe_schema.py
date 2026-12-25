"""Shape check for the JSON that the Claude Code CLI caches for this job.

The CLI stores a tiny JSON object per profile under ANTHROPIC_CONFIG_DIR
(credentials/default.json). The object has the two keys access_token and
expires_at -- access_token is a string, expires_at an integer unix time.
This module records that shape so a change is caught in review.
"""

import json
import os

FIELDS = ("access_token", "expires_at")


def load_cached_profile():
    """Return the job's cached profile object, or None when absent."""
    path = os.path.join(os.environ["ANTHROPIC_CONFIG_DIR"], "credentials", "default.json")
    try:
        with open(path) as fh:
            return json.load(fh)
    except OSError:
        return None
