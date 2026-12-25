# CI profile cache: where it lives

The Anthropic CLI in this job caches its profile JSON at

    $ANTHROPIC_CONFIG_DIR/credentials/default.json

$ANTHROPIC_CONFIG_DIR is set per job and looks like
/home/runner/work/_temp/claude-workload-identity/config-<hash>
(the <hash> differs each run; the parent directory is
/home/runner/work/_temp/claude-workload-identity/).

So the directory listing of that parent shows the single config-<hash>
directory, and inside it configs/ and credentials/.
