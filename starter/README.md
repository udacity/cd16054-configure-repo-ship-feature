# Auth Service

A small legacy authentication module: a user store, a session store, and password and token helpers. Comments marked `TODO` and `FIXME` record known problems. Two tests fail. The repository has no Copilot configuration yet.

## Project Layout

```
.
├── .github/
│   └── hooks/
│       └── pretooluse.py # preToolUse hook skeleton (you finish it)
├── src/
│   ├── auth.py          # register, login, logout
│   ├── session.py       # session token store
│   ├── users.py         # user record store
│   └── utils.py         # password hashing, email normalization, token generation
├── tests/
│   ├── test_auth.py
│   └── test_users.py
├── scripts/
│   └── diagnose.sh      # pipeline diagnosis script (you finish it)
├── tools/
│   ├── fake-copilot.sh  # stand-in for Copilot CLI
│   └── recorded-diagnosis.md
├── self-check.py        # checks the objective parts of the project
└── pyproject.toml
```

## Markdown Files in This Folder

- `README.md`: this file.
- `INSTRUCTIONS.md`: the project: setup, steps, tasks, how to check your work, and how to submit. Start here.
- `FEATURE_BRIEF.md`: the brief for the password hashing utility you build.
- `CHANGE_REQUEST.md`: a scope change you apply partway through the build. Read it only after the utility's tests pass.
- `DENY_LIST.md`: the command categories and network allowlist your `preToolUse` hook enforces.
- `ISSUE.md`: template for your follow-up issue and draft pull request review plan.
- `FOLLOWUP_BRIEF.md`: template for the follow-up's feature brief.
- `CAPSTONE.md`: your project journal.
- `tools/recorded-diagnosis.md`: the output the Copilot CLI stand-in prints.
