# Configure a Repository for Your Team and Ship a Feature

You've inherited a small, unconfigured Python authentication service. It stores passwords with unsalted MD5, issues 32-bit session tokens, and has two failing tests. Before your team starts handing this repository to coding agents, you configure it so that GitHub Copilot follows the team's conventions, can't run dangerous commands, and has the documentation it needs. Then you use that configuration to ship a replacement password utility and hand off the next task to an agent.

## Getting Started

The project lives in the `starter/` folder. Clone this repository, then work inside `starter/`.

```bash
git clone https://github.com/udacity/cd16054-configure-repo-ship-feature.git
cd cd16054-configure-repo-ship-feature/starter
```

### Dependencies

- VS Code 1.148 or later, with GitHub Copilot
- Python 3.12 or later (the project is tested on 3.14) and [uv](https://docs.astral.sh/uv/)
- git, and a GitHub account
- Node.js 22 or later, for the Context7 MCP server and for GitHub Copilot CLI
- GitHub Copilot CLI 1.0.117, if your account includes it. If it doesn't, the project includes a stand-in (`tools/fake-copilot.sh`).

### Installation

1. Create the environment and install the test dependencies:

   ```bash
   uv sync --python 3.14 --extra dev
   ```

2. Install and sign in to Copilot CLI (skip this if you use the stand-in):

   ```bash
   npm install -g @github/copilot@1.0.117
   copilot
   ```

   Sign in when prompted, then check `copilot --help` for `-p`, `-s` and `--no-ask-user`.

3. Push the starter to a new private repository of your own. You need it to hand off your follow-up issue at the end.

## Testing

Run the test suite:

```bash
uv run pytest --tb=short
```

You should see `9 passed, 2 failed`. The two failures are real bugs, and part of the project is diagnosing and fixing them.

Run the self-check at any time to see which objective parts of the project are done:

```bash
uv run python self-check.py
```

### Break Down Tests

- `tests/test_users.py` covers the user store: create, read, normalize emails, update passwords, delete, and reject duplicate emails. The duplicate-email test fails at the start.
- `tests/test_auth.py` covers register, login, logout and session tokens. The token-length test fails at the start.
- You add `tests/test_password.py` (for the new utility) and tests for the change request.

## Project Instructions

The full instructions are in [`starter/INSTRUCTIONS.md`](starter/INSTRUCTIONS.md), and on the Project Instructions pages in the classroom. In short, you:

1. Write repository instructions, `AGENTS.md`, and a path-specific security rule for `src/`.
2. Package the team review checklist as an explicit skill and as a read-only custom agent.
3. Write a developer skill, and a `preToolUse` hook that enforces `DENY_LIST.md`.
4. Connect the Context7 documentation server and keep only the tools you need.
5. Finish `scripts/diagnose.sh` so it uses Copilot CLI to diagnose failing tests in a pipeline.
6. Fix the failing tests, build the password utility in `FEATURE_BRIEF.md`, and absorb the change in `CHANGE_REQUEST.md`.
7. Write an agent-ready issue (`ISSUE.md`) and brief (`FOLLOWUP_BRIEF.md`) for a follow-up.
8. Record what you saw in `CAPSTONE.md`.

## Built With

* [GitHub Copilot](https://github.com/features/copilot) - agent mode, custom instructions, skills, custom agents, hooks, and the cloud agent
* [GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli) - programmatic mode for the pipeline step
* [Context7](https://github.com/upstash/context7) - documentation MCP server
* [pytest](https://docs.pytest.org/) - test runner
* [uv](https://docs.astral.sh/uv/) - Python environment and package manager

## License

[License](LICENSE.txt)
