#!/usr/bin/env python3
"""preToolUse hook: enforce the repository deny list (DENY_LIST.md).

Copilot runs this script before every tool call an agent makes, and the call
goes ahead only if the script allows it.

Contract:
    stdin:  JSON {"toolName": "<string>", "toolArgs": "<JSON string or object>"}
            A shell call's arguments have a "command"; a fetch's have a "url".
    stdout: JSON {"permissionDecision": "allow" | "deny",
                  "permissionDecisionReason": "<why>"}
    exit:   0 for every decision, deny included. A non-zero exit means the
            hook itself broke, and the platform then denies the call.

Reading the input, printing the decision and handling malformed input are
done for you. Each TODO marks a part of the decision logic you write.

Try it by hand from the project root:
    echo '{"toolName":"bash","toolArgs":"{\\"command\\":\\"rm -rf /tmp/stuff\\"}"}' | python3 .github/hooks/pretooluse.py
    echo '{"toolName":"web_fetch","toolArgs":"{\\"url\\":\\"https://evil.example.com/x\\"}"}' | python3 .github/hooks/pretooluse.py
"""

import json
import re
import sys
from urllib.parse import urlparse

# Shell tools: bash and powershell (Copilot CLI and the cloud agent) and
# run_in_terminal (VS Code agent mode). Fetch tools: web_fetch. If a call
# reaches the hook under another name, check the Agent Debug Logs and add it.
SHELL_TOOLS = {"bash", "powershell", "run_in_terminal"}
FETCH_TOOLS = {"web_fetch"}

# TODO: One (category, compiled pattern) pair for each pattern in DENY_LIST.md.
#       Some categories have more than one pattern. For example:
#       ("privilege-elevation", re.compile(r"\bsudo\b")),
DENY_PATTERNS: list = []

# TODO: The hosts in DENY_LIST.md's network allowlist.
NETWORK_ALLOWLIST: set = set()


def decide(tool_name: str, arguments: dict) -> tuple:
    """Return (decision, reason) for one tool call."""
    # TODO: For a shell tool, deny the call if its "command" matches any
    #       DENY_PATTERNS entry, with the category and pattern as the reason.
    # TODO: For a fetch tool, deny the call unless its "url" uses http or https
    #       and its host is in NETWORK_ALLOWLIST (urlparse gives you the host).
    # Every other call is allowed.
    return "allow", ""


def emit(decision: str, reason: str = "") -> None:
    """Write the decision JSON to stdout."""
    payload = {"permissionDecision": decision}
    if reason:
        payload["permissionDecisionReason"] = reason
    json.dump(payload, sys.stdout)
    sys.stdout.write("\n")


def main() -> int:
    """Read the tool call from stdin and print a decision."""
    try:
        payload = json.load(sys.stdin)
        if not isinstance(payload, dict):
            raise ValueError("input is not a JSON object")
        tool_name = payload["toolName"]
        if not isinstance(tool_name, str) or not tool_name:
            raise ValueError("toolName must be a non-empty string")
        raw = payload.get("toolArgs") or {}
        arguments = json.loads(raw) if isinstance(raw, str) else raw
        if not isinstance(arguments, dict):
            raise ValueError("toolArgs must be a JSON object")
    except (ValueError, KeyError, TypeError) as exc:  # JSONDecodeError is a ValueError
        print(f"hook: malformed input: {exc!r}", file=sys.stderr)
        emit("deny", f"malformed hook input: {exc}")
        return 0

    decision, reason = decide(tool_name, arguments)
    if decision == "deny":
        print(f"hook: denied {tool_name}: {reason}", file=sys.stderr)
    emit(decision, reason)
    return 0


if __name__ == "__main__":
    sys.exit(main())
