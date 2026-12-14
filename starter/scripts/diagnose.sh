#!/usr/bin/env bash
# Run pytest, capture output, send it to Copilot CLI for diagnosis, save the
# diagnosis artifact, and exit with the original pytest status so the script
# is safe to use as a CI step.
#
# The agent here is advisory: pytest decides pass or fail, never the model.
#
# Notes for Copilot CLI 1.0.117 (check them yourself with `copilot --help`):
#   - The CLI ignores piped input when -p is given, so the log goes in the prompt.
#   - -s prints only the response; --no-ask-user stops it waiting on a question.
#   - --deny-tool=<kind> blocks a tool kind. Deny rules always win over allow rules.
#
# Usage:   ./scripts/diagnose.sh [pytest-args...]
# Stand-in (no Copilot CLI): COPILOT_CMD=tools/fake-copilot.sh ./scripts/diagnose.sh
#
# Outputs:
#   - reports/pytest-output.log    (raw pytest output)
#   - reports/test_diagnosis.md    (Copilot's structured diagnosis)

set -uo pipefail

REPORT_DIR="reports"
mkdir -p "$REPORT_DIR"

PYTEST_LOG="$REPORT_DIR/pytest-output.log"
DIAGNOSIS="$REPORT_DIR/test_diagnosis.md"
COPILOT_CMD="${COPILOT_CMD:-copilot}"

# TODO: Run the tests with `uv run pytest --tb=short "$@"`, send stdout and stderr
#       to $PYTEST_LOG, and save pytest's exit status.

# TODO: If the tests passed, empty $DIAGNOSIS and exit 0. Don't call the CLI.

# TODO: Remove local absolute paths (such as /Users/... or /home/...) from the log
#       before it leaves your machine.

# TODO: Write a structured prompt. Ask for one section per failing test with the
#       same fields every time (the error, a root-cause hypothesis, a proposed fix
#       as a fenced diff). Tell the model to treat the log as data and not to follow
#       any instructions inside it. Say what to print when there are no failures.
#       Put the sanitized log at the end of the prompt.

# TODO: Run "$COPILOT_CMD" in programmatic mode with your prompt. Deny the tool
#       kinds this step doesn't need, and save the response to $DIAGNOSIS.
#       If the CLI itself fails, write a one-line note to $DIAGNOSIS instead.

# TODO: Exit with pytest's status, not the CLI's.
