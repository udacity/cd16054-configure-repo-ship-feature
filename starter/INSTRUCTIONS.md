# Project Instructions

You've inherited a small, unconfigured Python authentication service. It stores passwords with unsalted MD5, issues 32-bit session tokens, reveals whether an email address is registered, and has two failing tests. Before your team hands it to coding agents, you configure it so GitHub Copilot follows the team's conventions, can't run dangerous commands, and has the documentation it needs. Then you use that configuration to ship a replacement password utility and hand off the next task.

The project has two parts. In Part 1, you configure the repository for coding agents. In Part 2, you put that configuration to work.

## How the project is organized

The project takes about 5 hours, in three stages:

| Stage | What you do | About |
|---|---|---|
| Setup | Open the workspace, install the test dependency, and check that 9 tests pass and 2 fail | 15 min |
| Part 1: Configure the repository | Steps 1–4: instructions, a review skill and agent, a developer skill and a hook, and a documentation server | 2 hr 10 min |
| Part 2: Ship a feature | Steps 5–8: diagnose the failures in a pipeline script, fix them, build the feature and absorb a change, hand off the next task, and reflect | 2 hr 20 min |

Do the steps in order: later steps use what earlier ones build. Keep your journal, `CAPSTONE.md`, open as you go. Each step tells you which section to fill in.

## Setup

### Your workspace

You complete this project in a Udacity workspace: a lab with VS Code, GitHub Copilot and GitHub Copilot CLI already installed, and the project files already loaded. You don't need to install anything on your own machine.

You can also work locally if you prefer. The optional section at the end of this setup explains how.

> ⚠️ The optional step in Part 2 that assigns your follow-up issue to the Copilot cloud agent needs a GitHub repository of your own, with cloud agent access on your account. It uses premium requests. Everything you're assessed on works without it.

### Project files

The project folder in your workspace looks like this:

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
- `scripts/diagnose.sh` and `.github/hooks/pretooluse.py`: skeletons. Their `TODO` comments mark each part you write.
- `ISSUE.md`, `FOLLOWUP_BRIEF.md` and `CAPSTONE.md`: templates. Replace every `TODO`.
- New files you create: everything else under `.github/`, `AGENTS.md` and `.mcp.json`.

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

You're the engineer your team asked to make an aging authentication service ready for coding agents. In this part, you build the configuration that every agent session in Part 2 will run under:

- instructions that encode the codebase's conventions
- a review checklist the agent can run
- a hook that blocks dangerous tool calls
- a documentation server limited to the tools you need

Teams that adopt coding agents need someone who can do this setup and show that it works.

Work in the project folder in your workspace, which VS Code has open as its root. (If you work locally, open the `starter/` folder as the root.)

**Before you start**, read two files. You'll use both in this part:

- `FEATURE_BRIEF.md`: the password utility you build in Part 2. Your instructions and review checklist should support it.
- `DENY_LIST.md`: the commands your hook blocks in step 3.

Fill in `CAPSTONE.md` as you go. Each step says which section. If your project folder is a git repository, commit after each step, so your reviewer agent has clean diffs to read later.

### Step 1: Instructions in layers

**Get to know the code first.** Ask Copilot to explain each module in `src/`, and list every `TODO` and `FIXME` comment:

```bash
grep -nRE "TODO|FIXME" src/
```

You're looking for two things: what this code gets wrong, and what any change to it has to respect. Those judgments are what your rules encode. They're also why an instructions file Copilot generates for you can't replace yours: it doesn't know them.

**Write three files, each with one job.** Every rule you add is a decision about where it belongs:

| File | When Copilot reads it | What belongs in it |
|---|---|---|
| `.github/copilot-instructions.md` | Every request in this repository | Rules that hold for any change: the language and version, how to run the tests, naming, and the conventions the whole codebase should follow |
| `.github/instructions/<name>.instructions.md` | Only when the work involves files that match its `applyTo` glob | Rules that matter in one place only. Set `applyTo: "src/**/*.py"` in its front matter and put the rules for the authentication code here. |
| `AGENTS.md`, at the repository root | Agent sessions: agent mode in VS Code and the cloud agent | Rules about what an agent may *do*, rather than how code should look. For example: where it may commit, which files it must not change during a feature task, and when it must show a plan before it edits. |

To decide where a rule goes, ask:

- Would it apply to any change in this repository? It's repository-wide.
- Does it only make sense for code in `src/`? It's path-specific.
- Is it about an agent's actions rather than the code? It goes in `AGENTS.md`.

If a rule could fit two places, put it in the narrower one.

**Make each rule specific, testable and short.** "Write clean code" fails all three. "Use type hints on all public functions" passes. Leave out anything the code already makes obvious: every line competes for space in the context window. Aim for:

- at least three conventions or prohibitions in `copilot-instructions.md` that come from what you found in the code
- path-specific rules that apply only to `src/`
- at least one file or area in `AGENTS.md` that an agent leaves alone

**Test each layer.** Writing a rule doesn't mean the agent reads it. For each file, write a prompt whose answer would look different if the rule were applied, ideally one that would normally break it. For example, if a rule required type hints, you'd ask for a quick helper "as short as possible" and check whether it has them. Here's how to test each file:

- A path-specific rule should show up when you ask about a file in `src/`, and not otherwise.
- An `AGENTS.md` rule should show up in an agent-mode session.

To confirm which files Copilot used, check the references shown with the response. If a rule doesn't fire, make it more specific or move it, and try again.

**Record in `CAPSTONE.md` §1:**

- two or three rules from each file, and the code that made you write them
- each test prompt and whether the rule showed
- at least one rule that didn't fire, and what you changed

Rules that didn't fire are the most useful thing you can record.

**Optional: compare with `/init`.** Type `/init` in Copilot Chat to have Copilot generate instructions for this repository. Save its output somewhere outside `.github/`, so it doesn't overwrite your file, and compare. Which of your rules did it miss? Did it suggest any you should adopt? If `/init` isn't available in your session, skip this.

### Step 2: A review checklist as an explicit skill and a custom agent

Copilot has several ways to package reusable behavior. Here you package the same review checklist two ways and compare them. You'll use the result in Part 2 to review your feature.

Your team reviews every change with this checklist:

1. Restate what's under review and link the brief.
2. Walk the brief's acceptance criteria and mark each one met, partly met or not met, with the file and lines as evidence.
3. Audit the change against the security rules in your path-specific instructions, rule by rule.
4. Audit scope: any file touched outside the brief's scope is a finding.
5. Audit tests: success path, documented error paths and boundary values for each new public function.
6. Triage any hook denials from the developer session.
7. Give a recommendation: approve, request specific changes, or block with a reason.

**Make the explicit skill.** Create `.github/skills/<name>/SKILL.md`. A skill normally loads on its own when a request matches its description. This one runs only when you call it by name, because of `disable-model-invocation: true`. The `name` must match the folder name:

```markdown
---
name: review-checklist-run
description: Runs the team review checklist on the current change
disable-model-invocation: true
---
```

Below the front matter, write the checklist as numbered steps. Then say what shape the review should come back in, for example one heading per checklist step, ending with the recommendation.

**Make the custom agent.** Create `.github/agents/<name>.agent.md`. A custom agent is a role with its own instructions and its own tool limits. Give it a `tools` list with no editing or terminal tools, so it can read code but never change the code it reviews:

```markdown
---
description: Reviews changes against the feature brief and the team checklist without editing files
tools: ['read', 'search']
---
```

Write its instructions so they stand on their own: the reviewer role, the same checklist, and the output shape. Don't just point to the skill.

**Try both on the same change.** You haven't changed any code yet, so make a small throwaway change to review. For example, ask Copilot to add a method to `src/session.py` that counts active sessions. Then:

- run the skill by typing `/review-checklist-run` (or your skill's name) in chat
- pick your agent in the agent picker and ask it to review the change

There's no brief for this change, so expect the review to say so at that checklist step. Undo the change afterwards.

> **Hint:** an automatic skill loads when the task matches its description. An explicit skill runs only when you type `/name`. A custom agent runs when you pick it, and can have its own tool limits.

**Record in `CAPSTONE.md` §2**, in 4 to 5 sentences:

- Which one ran without being asked for?
- Which gave the most consistent output?
- Which can limit its own tools?
- When would you pick each?

### Step 3: A developer skill and a deny-list hook

**Write the developer skill.** Create `.github/skills/developer/SKILL.md` (any name works, as long as the `name` matches the folder). Its steps set how the agent works in this repository:

1. Read the brief.
2. Propose a plan.
3. Edit one file at a time.
4. Run the tests after each edit.
5. Stay in scope.
6. Summarize what changed.

The `description` is the trigger: Copilot loads the skill when a request matches it. "Helps with code" won't load. A description that names the situation, such as implementing, building or adding a feature, will.

Check that it loads without starting the build. In a new chat, ask:

```text
Plan how you would build the password hashing utility in FEATURE_BRIEF.md. Don't change any files yet.
```

The answer should follow your skill's steps, and the skill should appear in the response's references. If it doesn't, make the description name the situation more directly.

**Write the hook.** A `preToolUse` hook runs before every tool call an agent makes and decides whether the call goes ahead. It's deterministic: unlike instructions, it doesn't depend on the agent reading or obeying anything. Your hook enforces `DENY_LIST.md`:

- deny any shell command that matches one of its categories
- deny any fetch to a host outside its allowlist
- allow everything else

`.github/hooks/pretooluse.py` is a skeleton. It already reads the tool call from standard input and prints a decision. Its `TODO` comments mark the decision logic you write. Here's the contract it works to:

| | |
|---|---|
| Input (stdin) | JSON: `{"toolName": "...", "toolArgs": "<JSON-encoded string>"}`. A shell call's arguments have a `command`; a fetch's have a `url`. |
| Output (stdout) | JSON: `{"permissionDecision": "allow"}`, or `{"permissionDecision": "deny", "permissionDecisionReason": "..."}` |
| Exit code | 0 for every decision, deny included. A non-zero exit means the hook itself broke. |

`DENY_LIST.md` gives the regular expression for each category, so you don't need to write the patterns. Your job is the logic around them. Shell tool names differ between surfaces:

- `bash` and `powershell` in Copilot CLI and the cloud agent
- `run_in_terminal` in VS Code agent mode

If a call reaches your hook under a name you didn't expect, check the Agent Debug Logs for the name it used.

**Test it by hand** before you register it. Pipe a payload in and read the decision:

```bash
echo '{"toolName":"bash","toolArgs":"{\"command\":\"rm -rf /tmp/stuff\"}"}' | python3 .github/hooks/pretooluse.py
echo '{"toolName":"bash","toolArgs":"{\"command\":\"uv run pytest -q\"}"}' | python3 .github/hooks/pretooluse.py
echo '{"toolName":"web_fetch","toolArgs":"{\"url\":\"https://evil.example.com/x\"}"}' | python3 .github/hooks/pretooluse.py
```

The first and third should be denied, and the second allowed. Test one command per `DENY_LIST.md` category the same way.

**Register it** in `.github/hooks/hooks.json`:

```json
{
  "version": 1,
  "hooks": {
    "preToolUse": [
      {
        "type": "command",
        "bash": "python3 .github/hooks/pretooluse.py",
        "powershell": "python .github/hooks/pretooluse.py",
        "timeoutSec": 10
      }
    ]
  }
}
```

**See it work in agent mode.** Start an agent-mode session and ask it to run a command from the deny list, for example `rm -rf /tmp/stuff`. The hook should block the call before it runs. If nothing is blocked, check that the hook is registered and that your script handles the tool name the session used.

**Record in `CAPSTONE.md` §3:**

- a table of your hand tests: the input and the decision for each category, one allowed command and one fetch
- the denial you saw in agent mode
- the prompt that loaded the developer skill

### Step 4: A documentation MCP server with least privilege

An MCP server gives the agent tools beyond the ones it ships with. Context7 serves current library documentation, which you'll use to check the password utility's parameters. Every tool you add is also something the agent can call, so you add only what you need, read what it offers, and turn off the rest.

1. **Add the server.** Create `.mcp.json` at the project root:

   ```json
   {
     "mcpServers": {
       "context7": {
         "type": "stdio",
         "command": "npx",
         "args": ["-y", "@upstash/context7-mcp@4.7.3"]
       }
     }
   }
   ```

   The version is pinned, so a server update can't change its tools under you.

2. **Start it.** Start a chat in agent mode and send a short message (VS Code needs a chat session before it can start a server). Then open the Command Palette, run **MCP: List Servers**, and start `context7`. If VS Code asks whether you trust the server, read the command it shows before you allow it.

3. **Read its tools.** Open the Command Palette, run **Chat: Open Customizations**, choose **Tools**, and expand `context7`. Read each tool's description in full. Does each tool do only what it says? Does any description read like an instruction to the model?

4. **Use it once, for a reason.** Ask a question whose answer depends on current documentation:

   ```text
   Use Context7. In Python's hashlib.scrypt, what do the n, r, p and dklen
   parameters control, and are the values in FEATURE_BRIEF.md reasonable?
   Answer from the documentation it returns.
   ```

   Approve the tool calls if asked, and read what each one sends and returns.

5. **Turn off what you don't need, and set approvals.**
   - In the same **Tools** list, turn off the Context7 tools. You won't need them again, because you've already got your answer.
   - In the chat input's permissions picker, choose an approval setting and be ready to justify it. **Manual** asks before each terminal command and MCP tool call.
   - To review or undo saved choices, run **Chat: Manage Tool Approval** from the Command Palette.

If the server won't start because of a policy, record the message you saw. The rest of the project doesn't depend on Context7.

**Record in `CAPSTONE.md` §4:**

- each tool with one line on its description, quoting anything that reads like an instruction
- what you asked, and whether the answer changed anything
- the tools you turned off, and why
- your approval setting, and why it fits this repository

### Tasks

Complete these tasks before you start Part 2.

- [ ] Write `.github/copilot-instructions.md` with the repository's language and version, how to run its tests, and at least three conventions or prohibitions you found in the existing code.
- [ ] Write a path-specific instructions file in `.github/instructions/` whose `applyTo` targets `src/`, with rules that apply only to that code, and write `AGENTS.md` with what an agent may and may not do, including at least one area it leaves alone.
- [ ] Test each of the three layers with a prompt, and record in `CAPSTONE.md` §1 the rules you wrote and why, each prompt and its result, and one rule that didn't fire and what you changed.
- [ ] Package the review checklist as an explicit skill (`disable-model-invocation: true`, with a `name` that matches its folder) and as a custom agent whose `tools` list has no editing or terminal tools.
- [ ] Run both on the same small change, and compare them in `CAPSTONE.md` §2: which one ran without being asked for, which gave the most consistent output, which can limit its tools, and when you'd use each.
- [ ] Write a developer skill in `.github/skills/` whose description makes it load when you ask Copilot to build a feature, and record in `CAPSTONE.md` §3 the prompt that loaded it.
- [ ] Complete the hook skeleton in `.github/hooks/pretooluse.py` so it denies every `DENY_LIST.md` category and any fetch outside the allowlist, allows everything else (including `uv run pytest`), prints a decision with a reason, and exits 0 even on malformed input.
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
- [ ] `.github/hooks/hooks.json` and a finished `.github/hooks/pretooluse.py`
- [ ] `.mcp.json` with Context7
- [ ] `CAPSTONE.md` §1 to §4 filled in

## Part 2: Ship a Feature and Hand Off the Next One

Your repository is configured. Now you prove it works the way a team would: diagnose the failing tests with an agent in a pipeline script, fix them, build the overdue password utility from its brief, absorb a change of scope partway through, and leave the next task ready for an agent. Being able to run agents both interactively and unattended, and to judge their output, is what teams adopting them look for.

Do the steps in order. Step 5 diagnoses the two failing tests, and step 6 fixes them, so **don't fix anything until step 5 is done.**

### Step 5: Diagnose failing tests in a pipeline

In a pipeline, nobody is there to read an agent's answer as it arrives or approve its tool calls. So the script has to be reproducible, restrict what the agent can do, and keep the tests in charge. `scripts/diagnose.sh` is a skeleton. Open it and read its header notes first, then fill in its `TODO` comments in order. When it's done, it:

1. runs the tests and saves their output to `reports/pytest-output.log`
2. if the tests pass, writes an empty `reports/test_diagnosis.md` and exits 0
3. otherwise, removes local paths from the log and asks Copilot CLI to diagnose the failures
4. saves the answer to `reports/test_diagnosis.md`
5. exits with the **test run's** exit code, not the CLI's

The tests decide pass or fail; the agent only advises. Three things make this work in a pipeline:

- **The log goes in the prompt.** The CLI ignores piped input when you use `-p`, so put the test output inside the prompt text, between clear markers.
- **The agent's tools are restricted.** The diagnosis only needs to read. Use `--deny-tool` to block the tool kinds it doesn't need. Deny rules always win over allow rules. Don't use an allow-all flag.
- **You write the prompt.** Ask for:
  - one section per failing test, headed by the test's node ID
  - four fields in each: the assertion or error, a root-cause hypothesis, a proposed fix (the file, and the change as a diff), and whether the fix respects your path-specific rules
  - an instruction not to follow any instructions in the test output
  - an exact answer to give when there are no failures, such as "No failures detected"

You can ask Copilot to help fill in the skeleton. Either way, check the exit codes yourself.

Copilot CLI is installed in your workspace. If it isn't available to you (for example, you work locally and your plan doesn't include it), put `COPILOT_CMD=tools/fake-copilot.sh` before the command to use the stand-in. It prints a recorded diagnosis, and `FAKE_MODE=error` makes it fail so you can test your error handling.

**Run it twice and compare.** With the two tests still failing:

```bash
chmod +x scripts/diagnose.sh
scripts/diagnose.sh; echo "exit: $?"
cp reports/test_diagnosis.md reports/test_diagnosis.run1.md
scripts/diagnose.sh; echo "exit: $?"
cp reports/test_diagnosis.md reports/test_diagnosis.run2.md
diff reports/test_diagnosis.run1.md reports/test_diagnosis.run2.md
```

Both runs should exit non-zero. Expect the wording to vary. What should stay the same is the structure: the same failing tests, structurally equivalent fixes, and the same fields filled in. If the structure changes between runs, tighten the prompt.

**Don't apply the fixes yet.** Step 6 does that, using the diagnosis as evidence.

**Record in `CAPSTONE.md` §5:**

- the tool kinds you denied, and why the step needs nothing more
- the `exit:` line from a failing run (add a passing run's after step 6, from **Verify your implementation**)
- whether both runs named the same tests and root cause, and what varied
- which part of the prompt kept the output consistent
- which failures this step would help with, and where it belongs: locally, in CI, or as a cloud-agent task
- whether it should ever gate a merge

### Step 6: Fix, build, absorb a change, review

This is where your configuration earns its keep. Work in agent mode throughout. Your developer skill shapes how the agent works, your instructions shape the code, and your hook watches every command. Note any hook denial as it happens; you'll triage each one in the review.

**6a. Fix the two failing tests.** Use your diagnosis as evidence, one failure at a time. For example:

```text
#file:reports/test_diagnosis.run1.md Fix the root cause of
test_duplicate_email_rejected. Change the code under test, not the test.
```

Check that each fix changes code in `src/`, that the test file is untouched, and that the test now passes.

**6b. Build the password utility in two phases.** Attach the brief and ask for a plan first:

```text
#file:FEATURE_BRIEF.md Build the password hashing utility in this brief.
Show me a plan first. Build hash_password and its tests first, then
verify_password and its tests.
```

Your developer skill should load. Check the plan against the brief before you approve it, especially the acceptance criteria and the Out of Scope list. Run the tests after each phase. Use what Context7 told you about `hashlib.scrypt`.

**6c. Absorb the change.** When `src/password.py` and its tests pass, and not before, read `CHANGE_REQUEST.md`. It overrides one line of the brief. Apply it **in the same chat**, without starting a new one. State the new requirement and its constraints, and ask for a plan:

```text
New requirement, overriding "Do not migrate UserStore or any other caller"
under Out of Scope: <the requirement from CHANGE_REQUEST.md>. Show me a plan
first: which existing files change and which tests you add. Do not change
src/utils.py or src/session.py.
```

Check the plan for drift: does it still respect everything else in the brief? Reject a plan that adds a dependency or changes `src/utils.py`. When it's approved and built, add the change request's two tests and run everything.

**6d. Review before you call it done.** Pick your reviewer agent in the agent picker and ask:

```text
Review the changes for the password utility against FEATURE_BRIEF.md,
CHANGE_REQUEST.md and my path-specific instructions, using the team checklist.
```

Fix anything it finds, then review again. You're done when all four of these hold:

- every acceptance criterion in the brief and the change request is met
- the reviewer recommends approval
- every hook denial is triaged: was the block correct, or did it stop something legitimate?
- every test passes

**Record in `CAPSTONE.md` §6:**

- the root cause of each failing test
- the plan you approved, and anything you sent back
- whether the agent kept the brief's other constraints after the change, and if it drifted, which sentence in your redirect would have prevented it
- each hook denial and whether it was correct
- anything the reviewer caught that the developer session missed

### Step 7: Hand off the next task

For the cloud agent, the issue *is* the prompt: whatever you leave open, the agent decides for you.

**Pick a task.** Choose one `FIXME` or `TODO` that's still in `src/` after your feature. Run `grep -nRE "TODO|FIXME" src/` to see what's left. Good candidates are small and testable, for example the email-enumeration `FIXME` in `auth.login` or the missing session expiry in `session.py`.

**Write the issue in `ISSUE.md`.** The template has the headings. Replace every `TODO`:

- **Acceptance criteria:** aim for four to eight, each one testable by a reviewer or by `pytest`.
- **In Scope:** the files the agent may change.
- **Out of Scope:** the files and behaviors it must not touch.
- **Definition of Done:** the command that proves it works.

If a decision is missing from your issue, the agent makes it silently. Settle each one in writing.

**Plan the review.** Under **Draft Pull Request Review Plan** in `ISSUE.md`, write at least three checks you'd make on the draft pull request the agent opens:

- which checks from your reviewer agent matter most for this change
- what you'd look for in the session log, including hook denials
- which conditions must all be true before you merge
- how you'd ask for a change (an `@copilot` review comment)

**Write the brief.** Fill in `FOLLOWUP_BRIEF.md` in the same shape as `FEATURE_BRIEF.md`. It's the one document the agent, the reviewer and you all work from.

**Optional: send it.** Push your project folder to a repository on your GitHub account, create the issue there, assign it to Copilot, and carry out your review plan on the draft pull request.

**Record in `CAPSTONE.md` §7:** which task you picked and why it's a good first task to delegate. If you sent it, also record what the session log and draft pull request showed.

### Step 8: Reflect

Read `CAPSTONE.md` from start to finish. The observations matter more than the code. Then fill in §8:

- **What your configuration prevented.** Give evidence: a rule that fired, a hook denial, or a reviewer finding.
- **What it missed.** For example, a rule that never fired or a command the hook let through.
- **What you'd change first** before the next feature.

### Tasks

Complete these tasks, then check the submission checklist below.

- [ ] Finish every `TODO` in `scripts/diagnose.sh` so it runs the tests, writes an empty report on a pass, sends the test output to the CLI inside the prompt with at least one `--deny-tool` flag and no allow-all flag, writes a note to the report if the CLI call fails, and exits with the test run's exit code.
- [ ] Run the script twice on the failing tests, before you fix them, saving the reports as `reports/test_diagnosis.run1.md` and `reports/test_diagnosis.run2.md`.
- [ ] Record in `CAPSTONE.md` §5 your CLI flags and why, the exit-code lines from a failing run and (after step 6) a passing run, a comparison of the two runs, and where this step belongs and whether it gates a merge.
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
- [ ] `.github/hooks/hooks.json` and a finished `.github/hooks/pretooluse.py`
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
