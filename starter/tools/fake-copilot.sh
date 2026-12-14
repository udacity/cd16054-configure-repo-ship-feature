#!/usr/bin/env bash
# Stand-in for Copilot CLI, for learners who can't install or sign in to it.
# It ignores its arguments and prints a recorded diagnosis of this repo's two
# failing tests, so you can still check how diagnose.sh handles exit codes.
#   COPILOT_CMD=tools/fake-copilot.sh ./scripts/diagnose.sh
#   FAKE_MODE=error COPILOT_CMD=tools/fake-copilot.sh ./scripts/diagnose.sh   (simulates a CLI failure)
if [ "${FAKE_MODE:-}" = "error" ]; then echo "copilot: simulated failure" >&2; exit 1; fi
cat "$(dirname "$0")/recorded-diagnosis.md"
