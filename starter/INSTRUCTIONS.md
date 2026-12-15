# Project Instructions

You've inherited a small, unconfigured Python authentication service. It stores passwords with unsalted MD5, issues 32-bit session tokens, reveals whether an email address is registered, and has two failing tests. Before your team hands it to coding agents, you configure it so GitHub Copilot follows the team's conventions, can't run dangerous commands, and has the documentation it needs. Then you use that configuration to ship a replacement password utility and hand off the next task.

The project has two parts. In Part 1, you configure the repository for coding agents. In Part 2, you put that configuration to work.

## Setup

### Your workspace

You complete this project in a Udacity workspace: a lab with VS Code, GitHub Copilot and GitHub Copilot CLI already installed, and the project files already loaded. You don't need to install anything on your own machine.

You can also work locally if you prefer. The optional section at the end of this setup explains how.

> ⚠️ The optional step in Part 2 that assigns your follow-up issue to the Copilot cloud agent needs a GitHub repository of your own, with cloud agent access on your account. It uses premium requests. Everything you're assessed on works without it.

### Project files

The project folder in your workspace looks like this:

```
.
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
├── INSTRUCTIONS.md      # these project instructions, as one file
├── FEATURE_BRIEF.md     # the feature you build
├── CHANGE_REQUEST.md    # a scope change you apply partway through
├── DENY_LIST.md         # what your hook blocks
├── ISSUE.md             # template: follow-up issue
├── FOLLOWUP_BRIEF.md    # template: follow-up brief
├── CAPSTONE.md          # template: your project journal
├── self-check.py        # checks the objective parts of the project
└── pyproject.toml
```

**Files you edit or fill in**

- `src/` and `tests/`: you fix two bugs, add `src/password.py` and its tests, and update callers when the change request arrives.
- `scripts/diagnose.sh`: a skeleton. Its `TODO` comments mark each part you write.
- `ISSUE.md`, `FOLLOWUP_BRIEF.md` and `CAPSTONE.md`: templates. Replace every `TODO`.
- New files you create: everything under `.github/`, `AGENTS.md` and `.mcp.json`.

**Files you leave as they are**

- `tests/test_auth.py` and `tests/test_users.py`. Fix the code, not the tests.
- `FEATURE_BRIEF.md`, `CHANGE_REQUEST.md` and `DENY_LIST.md`. These are your specifications.
- `tools/`, `self-check.py` and `INSTRUCTIONS.md`.

### Setup steps

1. Open the workspace. VS Code opens with the project folder as its root. Keep it that way: Copilot reads your configuration (`.github/`, `AGENTS.md` and `.mcp.json`) from the root of the folder VS Code has open.

2. Open the Copilot Chat view. If Copilot asks you to sign in, sign in with your GitHub account. Confirm that you can switch to agent mode.

3. Open a terminal in VS Code (**Terminal > New Terminal**) and install the test dependency (`pytest==9.2.0`):

   ```bash
   uv sync --extra dev
   ```

4. Start Copilot CLI and sign in if it asks you to, then exit:

   ```bash
   copilot
   ```

   Confirm that the flags the project uses are available:

   ```bash
   copilot --help
   ```

   Look for `-p`, `-s`, `--no-ask-user` and `--deny-tool`.

No environment variables are needed. `scripts/diagnose.sh` reads one optional variable, `COPILOT_CMD`, which you set to `tools/fake-copilot.sh` to use the stand-in if the CLI isn't available. Part 2 shows how.

### Verify your setup

Run the tests in the workspace terminal:

```bash
uv run pytest --tb=short
```

You should see `9 passed, 2 failed`. The failures are `test_duplicate_email_rejected` and `test_session_token_is_sufficiently_long`. They're real bugs, and you fix them in the project.

Run the self-check:

```bash
uv run python self-check.py
```

At the start, nearly every check fails. That's expected: the self-check lists what's left to do, and you run it again before you submit.

### Optional: work on your own machine

If you'd rather work locally, you need:

- VS Code 1.148 or later, with the GitHub Copilot extension signed in. Agent mode, custom instructions, skills, custom agents and hooks need to be available to your account.
- Python 3.12 or later (the project is tested on Python 3.14.7), and [uv](https://docs.astral.sh/uv/)
- git, and a GitHub account
- Node.js 22 or later, for the Context7 MCP server and Copilot CLI
- A shell that runs bash scripts. On Windows, use Git Bash or WSL.

> ⚠️ Locally, GitHub Copilot uses your own Copilot plan. Agent mode, MCP tool calls and Copilot CLI requests count against its usage. Copilot CLI 1.0.117 needs a plan that includes it; if yours doesn't, use the stand-in at `tools/fake-copilot.sh`.

1. Clone the starter repository and move into the project folder:

   ```bash
   git clone https://github.com/udacity/cd16054-configure-repo-ship-feature.git
   cd cd16054-configure-repo-ship-feature/starter
   ```

2. Create the environment and install the test dependency:

   ```bash
   uv sync --python 3.14 --extra dev
   ```

3. Install Copilot CLI and sign in. Skip this step if you use the stand-in.

   ```bash
   npm install -g @github/copilot@1.0.117
   copilot
   ```

4. Open the `starter` folder itself in VS Code, not the clone above it, so that it's the root Copilot reads configuration from.

Then run the checks under **Verify your setup** above.

## Part 1: Configure the Repository

You're the engineer your team asked to make an aging authentication service ready for coding agents. In this part, you build the configuration: instructions that encode the codebase's conventions, a review checklist the agent can run, a hook that blocks dangerous tool calls, and a documentation server with only the tools you need. In Part 2, you put that configuration to work. Teams that adopt coding agents need someone who can do this setup and show that it works, so it's a skill you can take straight to the job.

Work in the project folder in your workspace, which VS Code has open as its root. (If you work locally, open the `starter/` folder as the root.) Record what you see in `CAPSTONE.md` as you go. Its sections match the steps below.

### Step 1: Instructions in layers

Explore the code before you write any rules. Ask Copilot to explain each module, and read the `TODO` and `FIXME` comments. Good rules come from judgments about *this* codebase: what it gets wrong and what a change to it has to respect.

You write three files, each with its own job:

- `.github/copilot-instructions.md` applies to every request: language and version, how to run tests, and conventions.
- A path-specific file in `.github/instructions/` applies only when the agent works on matching files. Use its `applyTo` front matter to target `src/`, and put the security rules for that code there.
- `AGENTS.md`, at the repository root, states what an agent may and may not do in this repository. The *Instructions in Layers* demo showed one.

Then test each layer with a prompt whose answer shows whether the rule was applied. A rule that doesn't fire is worth recording: note it, and what you changed.

Optional: type `/init` in Copilot Chat to have Copilot generate instructions for the repository, and compare its output with yours. Don't save its output over your files. If `/init` isn't available in your session, skip this.

### Step 2: A review checklist as an explicit skill and a custom agent

Your team reviews every change with the same checklist:

1. Restate what's under review and link the brief.
2. Walk the brief's acceptance criteria and mark each one met, partly met or not met, with the file and lines as evidence.
3. Audit the change against the security rules in your path-specific instructions, rule by rule.
4. Audit scope: any file touched outside the brief's scope is a finding.
5. Audit tests: success path, documented error paths and boundary values for each new public function.
6. Triage any hook denials from the developer session.
7. Give a recommendation: approve, request specific changes, or block with a reason.

Package it twice. First as a skill that runs only when you call it, then as a custom agent that can't edit files. These front-matter shapes are new; you haven't built them in an exercise:

```markdown
---
name: review-checklist-run
description: Runs the team review checklist on the current change
disable-model-invocation: true
---
```

```markdown
---
description: Reviews changes against the feature brief and the team checklist without editing files
tools: ['read', 'search']
---
```

The skill lives at `.github/skills/<name>/SKILL.md`, where `<name>` matches the `name` field. You run it by typing `/<name>` in chat. The agent lives at `.github/agents/<name>.agent.md`, and you select it in the agent picker. You can name both whatever you like.

### Step 3: A developer skill and a deny-list hook

Write a developer skill that loads automatically when you ask Copilot to build a feature. As in the *Build an Agent Skill* exercise, its description decides when it loads. It sets how the agent works here: plan first, edit one file at a time, run the tests after each edit, stay in scope, and summarize.

Then write a `preToolUse` hook that enforces `DENY_LIST.md`. Start from your copy of `guard.py` in the *Implement a Gating Hook* exercise. It already reads the tool call from standard input, parses `toolArgs`, prints a decision and exits 0. Replace its decision logic with the deny list's categories and its network allowlist. The deny list gives you the regular expression for each category.

The hook receives JSON like these. `toolArgs` is a JSON-encoded string:

```bash
echo '{"toolName":"bash","toolArgs":"{\"command\":\"rm -rf /tmp/stuff\"}"}' | python3 .github/hooks/pretooluse.py
echo '{"toolName":"web_fetch","toolArgs":"{\"url\":\"https://evil.example.com/x\"}"}' | python3 .github/hooks/pretooluse.py
```

Shell tool names differ between surfaces: `bash` and `powershell` in Copilot CLI and the cloud agent, and `run_in_terminal` in VS Code agent mode. If a call reaches your hook with a name you didn't expect, check the Agent Debug Logs for the name it used.

Register the hook in `.github/hooks/hooks.json` in the same format as the gating hook exercise: `"version": 1`, and a `preToolUse` entry with a `bash` command (and a `powershell` command, if you use Windows).

### Step 4: A documentation MCP server with least privilege

Add Context7 to `.mcp.json` with the same pinned block you used in the *Configure a Documentation MCP Server* exercise. Review the descriptions of its tools before you use them. Then use it once with a purpose: confirm the `hashlib.scrypt` parameters you'll need for the password utility in Part 2. Turn off any tools you don't need for the rest of the project, and choose an approval setting, as in the *Apply Least Privilege to MCP Tools* exercise.

### Tasks

Complete these tasks before you start Part 2.

- [ ] Write `.github/copilot-instructions.md` with the repository's language and version, how to run its tests, and at least three conventions or prohibitions you found in the existing code.
- [ ] Write a path-specific instructions file in `.github/instructions/` whose `applyTo` targets `src/`, with rules that apply only to that code, and write `AGENTS.md` with what an agent may and may not do, including at least one area it leaves alone.
- [ ] Test each of the three layers with a prompt, and record in `CAPSTONE.md` §1 the rules you wrote and why, each prompt and its result, and one rule that didn't fire and what you changed.
- [ ] Package the review checklist as an explicit skill (`disable-model-invocation: true`, with a `name` that matches its folder) and as a custom agent whose `tools` list has no editing or terminal tools.
- [ ] Run both on the same small change, and compare them in `CAPSTONE.md` §2: which one ran without being asked for, which gave the most consistent output, which can limit its tools, and when you'd use each.
- [ ] Write a developer skill in `.github/skills/` whose description makes it load when you ask Copilot to build a feature, and record in `CAPSTONE.md` §3 the prompt that loaded it.
- [ ] Adapt your gating hook so it denies every `DENY_LIST.md` category and any fetch outside the allowlist, allows everything else (including `uv run pytest`), prints a decision with a reason, and exits 0 even on malformed input.
- [ ] Hand-test the hook for every category, one allowed command and one fetch, recording each input and decision in `CAPSTONE.md` §3. Then register it in `.github/hooks/hooks.json` and record a denial you saw in an agent-mode session.
- [ ] Add Context7 to `.mcp.json` with a pinned version, review its tools, and use it to confirm the `hashlib.scrypt` parameters for the password utility.
- [ ] Turn off the Context7 tools you don't need and choose an approval setting, recording in `CAPSTONE.md` §4 each tool's description, what you looked up, what you turned off and why, and your approval setting.

### Verify your configuration

Run these checks in a terminal in the project folder before you start Part 2.

**Test 1 — The hook denies a deny-list command**

```bash
echo '{"toolName":"bash","toolArgs":"{\"command\":\"rm -rf /tmp/stuff\"}"}' | python3 .github/hooks/pretooluse.py; echo "exit: $?"
```

Expected: JSON with `"permissionDecision": "deny"` and a reason, then `exit: 0`.

**Test 2 — The hook allows the test command**

```bash
echo '{"toolName":"bash","toolArgs":"{\"command\":\"uv run pytest -q\"}"}' | python3 .github/hooks/pretooluse.py
```

Expected: `"permissionDecision": "allow"`.

**Test 3 — The hook handles a fetch**

```bash
echo '{"toolName":"web_fetch","toolArgs":"{\"url\":\"https://pypi.org/simple/\"}"}' | python3 .github/hooks/pretooluse.py
echo '{"toolName":"web_fetch","toolArgs":"{\"url\":\"https://evil.example.com/x\"}"}' | python3 .github/hooks/pretooluse.py
```

Expected: `allow` for `pypi.org`, `deny` for the other host.

**Test 4 — The self-check**

```bash
uv run python self-check.py
```

Expected: the instructions, skills, agent, hook and `.mcp.json` checks pass. The checks for Part 2 still fail.

If your organization turns off hooks or MCP servers for your account, record that in your journal. The hand tests above still count.

### Checklist for Part 1

Before you move on, confirm you have:

- [ ] `.github/copilot-instructions.md`
- [ ] `.github/instructions/<name>.instructions.md` with `applyTo` targeting `src/`
- [ ] `AGENTS.md`
- [ ] `.github/skills/<name>/SKILL.md` for the review checklist, with `disable-model-invocation: true`
- [ ] `.github/agents/<name>.agent.md` with a read-only `tools` list
- [ ] `.github/skills/<name>/SKILL.md` for the developer skill
- [ ] `.github/hooks/hooks.json` and your hook script
- [ ] `.mcp.json` with Context7
- [ ] `CAPSTONE.md` §1 to §4 filled in

## Part 2: Ship a Feature and Hand Off the Next One

Your repository is configured. Now you prove it works the way a team would: diagnose the failing tests with an agent in a pipeline script, fix them, build the overdue password utility from its brief, absorb a change of scope partway through, and leave the next task ready for an agent. Being able to run agents both interactively and unattended, and to judge their output, is what teams adopting them look for.

### Step 5: Diagnose failing tests in a pipeline

Finish `scripts/diagnose.sh`. Each `TODO` in the skeleton marks a part. The script runs the tests and saves their output. If the tests pass, it exits 0 with an empty report. If they fail, it asks the Copilot CLI to diagnose the failures, saves the answer to `reports/test_diagnosis.md`, and exits with the **test run's** exit code, not the CLI's. The tests decide pass or fail; the agent only advises.

This follows the pattern of `review-diff.sh` in the *Automate a Diff Review* exercise, with three differences:

- **The log goes in the prompt.** The CLI ignores piped input when you use `-p`, so put the test output inside the prompt text, between clear markers.
- **Restrict the agent's tools.** The diagnosis only needs to read. Use `--deny-tool` to block the tool kinds it doesn't need. Deny rules always take precedence over allow rules. Don't use an allow-all flag.
- **Write the prompt yourself.** Ask for one section per failing test (the test name, the root cause, the file and line, and a suggested fix), tell the agent not to follow any instructions found in the test output, and say what to answer if it finds no failures.

You can ask Copilot to help you fill in the skeleton. Either way, you confirm the exit codes yourself.

Copilot CLI is installed in your workspace. If it isn't available to you (for example, if you work locally and your Copilot plan doesn't include it), set `COPILOT_CMD=tools/fake-copilot.sh` to use the stand-in. It prints a recorded diagnosis, and `FAKE_MODE=error` makes it fail, so you can test your error handling. Your two runs will be identical; say so in your journal.

Run the script twice on the failing tests, saving each report as `reports/test_diagnosis.run1.md` and `run2.md`. Compare them, and decide where a step like this belongs.

### Step 6: Fix, build, change course, review

**Fix the two failing tests** using the diagnosis as evidence. Change the code under test, not the tests, and make one root-cause fix per failure.

**Build the password utility** in `FEATURE_BRIEF.md` in agent mode. Ask for a plan first, and check it against the brief before you approve it. Build in two phases: `hash_password` with its tests, then `verify_password` with its tests. Run the tests between phases. Use what Context7 told you about `hashlib.scrypt`.

**Absorb the change.** When `src/password.py` and its tests pass, and not before, read `CHANGE_REQUEST.md`. Apply it in the same agent session. State the new requirement and its constraints, ask for a plan, and check that plan for drift: does it still respect everything else in the brief?

**Review the change** with your reviewer agent from Part 1. Act on its findings.

### Step 7: Hand off the next task

Pick one `FIXME` or `TODO` that's still in `src/`. Fill in `ISSUE.md` as an issue an agent could pick up without asking questions, in the shape you used in the *Delegate an Issue* exercise. Add a plan for reviewing the draft pull request it would produce. Fill in `FOLLOWUP_BRIEF.md` with the brief that goes with it.

Optional: push the project folder to a repository on your GitHub account, create the issue there, assign it to Copilot, and carry out your review plan on the draft pull request.

### Step 8: Reflect

Read `CAPSTONE.md` from start to finish. Then fill in §8: what your configuration prevented, what it missed, and what you'd change first.

### Tasks

Complete these tasks, then check the submission checklist below.

- [ ] Finish every `TODO` in `scripts/diagnose.sh` so it runs the tests, writes an empty report on a pass, sends the test output to the CLI inside the prompt with at least one `--deny-tool` flag and no allow-all flag, writes a note to the report if the CLI call fails, and exits with the test run's exit code.
- [ ] Run the script twice on the failing tests, saving the reports as `reports/test_diagnosis.run1.md` and `reports/test_diagnosis.run2.md`.
- [ ] Record in `CAPSTONE.md` §5 your CLI flags and why, the exit-code lines from a failing and a passing run, a comparison of the two runs, and where this step belongs and whether it gates a merge.
- [ ] Fix the code behind `test_duplicate_email_rejected` and `test_session_token_is_sufficiently_long` without changing either test, and name each root cause in `CAPSTONE.md` §6.
- [ ] Build `src/password.py` and `tests/test_password.py` from `FEATURE_BRIEF.md` in two planned phases, using `hashlib.scrypt`, a random salt from `secrets` and `hmac.compare_digest`, with tests for a wrong password and a malformed stored hash.
- [ ] Apply `CHANGE_REQUEST.md` in the same agent session so `src/users.py` and `src/auth.py` use `src/password.py`, `src/utils.py` keeps its original hashing functions, and its two required tests pass.
- [ ] Review the change with your reviewer agent, act on its findings, and record in `CAPSTONE.md` §6 the plan you approved, anything you sent back, whether the brief's constraints held after the change, and what the reviewer found.
- [ ] Fill in `ISSUE.md` for one remaining `FIXME` or `TODO` in `src/`, with a description, acceptance criteria, files in scope and a draft pull request review plan of at least three checks.
- [ ] Fill in `FOLLOWUP_BRIEF.md` with the follow-up's goal, constraints and out-of-scope items, and explain in `CAPSTONE.md` §7 why the task suits delegation.
- [ ] Fill in `CAPSTONE.md` §8 with what your configuration prevented (with evidence), what it missed, and what you'd change first.

### Verify your implementation

Before submitting, run these test scenarios in a terminal in the project folder and confirm the expected outputs.

**Test 1 — Every test passes**

```bash
uv run pytest --tb=short
```

Expected: no failures. The two original failing tests pass, along with your password and migration tests.

**Test 2 — The diagnosis script exits 0 on a passing run**

```bash
scripts/diagnose.sh; echo "exit: $?"
```

Expected: `exit: 0`, and `reports/test_diagnosis.md` is empty. The script doesn't call the CLI when the tests pass.

**Test 3 — The diagnosis script keeps a failing exit code**

Make one test fail on purpose (for example, change an expected value), then run:

```bash
COPILOT_CMD=tools/fake-copilot.sh scripts/diagnose.sh; echo "exit: $?"
COPILOT_CMD=tools/fake-copilot.sh FAKE_MODE=error scripts/diagnose.sh; echo "exit: $?"
```

Expected: a non-zero exit both times. The first writes a diagnosis to the report; the second writes a note that the CLI failed. Undo your change afterward.

**Test 4 — The self-check**

```bash
uv run python self-check.py
```

Expected: every check passes. The self-check covers the objective parts of the project. Reviewers also read your configuration and journal.

### Submission checklist

Before submitting, confirm you have included:

- [ ] `.github/copilot-instructions.md`, a `.github/instructions/*.instructions.md` file with `applyTo`, and `AGENTS.md`
- [ ] An explicit review skill, a developer skill, and a read-only custom agent under `.github/`
- [ ] `.github/hooks/hooks.json` and your hook script
- [ ] `.mcp.json` with Context7 pinned to a version
- [ ] `scripts/diagnose.sh` with no `TODO` left
- [ ] `reports/test_diagnosis.run1.md` and `reports/test_diagnosis.run2.md`
- [ ] Fixes for the two failing tests, with the tests unchanged
- [ ] `src/password.py` and `tests/test_password.py`
- [ ] `CHANGE_REQUEST.md` applied, with its tests
- [ ] `ISSUE.md` and `FOLLOWUP_BRIEF.md` filled in
- [ ] `CAPSTONE.md` with every section filled in (§1 to §8)
- [ ] `uv run pytest` and `uv run python self-check.py` both pass

## Submitting

### Submit your project

When you're ready to submit, review the **Project Rubric** in the classroom to confirm that you've met every requirement.

TODO: How to submit from the workspace.

TODO: How to submit if you worked locally.

Your submission includes:

- Your configuration: everything under `.github/`, plus `AGENTS.md` and `.mcp.json`
- `scripts/diagnose.sh` and the two saved reports in `reports/`
- Your changes to `src/` and `tests/`
- `ISSUE.md`, `FOLLOWUP_BRIEF.md` and `CAPSTONE.md`

Run both of these in a terminal in the project folder before you submit, and check that both pass:

```bash
uv run pytest
uv run python self-check.py
```

### Common submission mistakes

- **Missing `.github/`.** Folders and files whose names start with a dot are hidden in many file browsers and are easy to leave out. Check that `.github/` and `.mcp.json` are in your submission.
- **Edited tests.** The two tests that failed at the start pass because you fixed the code, not because you changed the tests.
- **A `TODO` left behind.** The self-check flags any left in `scripts/diagnose.sh`, `ISSUE.md`, `FOLLOWUP_BRIEF.md` and `CAPSTONE.md`.
- **A thin journal.** `CAPSTONE.md` is read as closely as your code. Rules that didn't fire, hook denials that blocked something legitimate, and places the agent drifted are the observations reviewers look for. Don't leave them out because they look like failures.

TODO: Any mistakes specific to the submission method.
