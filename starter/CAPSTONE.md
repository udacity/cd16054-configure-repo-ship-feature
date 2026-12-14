# Project Journal

Record what you observe as you work. The observations are the deliverable here, more than the code: rules that *didn't* fire, hook denials that blocked something legitimate, and places the agent drifted are the most useful entries. Replace every `TODO` before you submit.

## 1. Repository Configuration

### Rules I wrote and why

TODO: For each file (`.github/copilot-instructions.md`, `.github/instructions/audit.instructions.md`, `AGENTS.md`), name two or three rules and the code in this repository that made you write them.

### Probing each layer

TODO: For each layer, give the prompt you used to test it, and say whether the response showed the rule. Include at least one rule that didn't fire, and what you changed.

| Layer | Probe prompt | Did the rule fire? | Change made |
|---|---|---|---|
| Repository-wide | TODO | TODO | TODO |
| Path-specific | TODO | TODO | TODO |
| `AGENTS.md` | TODO | TODO | TODO |

### Optional: `/init` comparison

If you ran `/init`: which rules did yours have that the generated file missed, and which of its rules would you adopt?

## 2. Review Checklist: Explicit Skill and Custom Agent

TODO: In 4 to 5 sentences: which one ran without being asked for? Which gave the most consistent output on the same change? Which one can limit its own tools? When would you pick each?

## 3. Developer Skill and Hook

### Hook tests

TODO: For each `DENY_LIST.md` category, plus one allowed command and one fetch, give the input you piped to the hook and the decision it printed.

| Category or case | Input | Decision |
|---|---|---|
| TODO | TODO | TODO |

### In agent mode

TODO: Describe the command you used to confirm that the registered hook blocks a denied call in agent mode, and what the session showed. Did the developer skill load when you expected? Which prompt loaded it?

## 4. Documentation MCP Server

### Tools reviewed

TODO: List each Context7 tool with one line on what its description says it does. Quote anything that reads like an instruction to the model.

### What I looked up

TODO: What did you ask Context7 to confirm for the password utility, and did the answer change anything?

### Tools disabled

TODO: Which tools did you turn off for the rest of the work, and why?

### Approval setting

TODO: Your permissions setting and why it fits this repository.

## 5. Pipeline Diagnosis

### CLI flags

TODO: Which tool kinds did you deny, and why does this step need nothing more? If you used the stand-in (`tools/fake-copilot.sh`), say why.

### Exit codes

TODO: Paste the `exit:` line from one failing run and one passing run.

### Two runs compared

TODO: Did both runs name the same failing tests and the same root cause? Was the variance only in wording, or a different diagnosis?

### What worked and where it belongs

TODO: Which part of the prompt kept the output consistent? For which kinds of failure would this step help, and for which would it be noise? Should it run locally, in CI, or as a cloud-agent task? Should it ever gate a merge? Why?

## 6. Build, Fixes and Mid-Task Change

TODO: Note the plan you approved and anything you sent back. For each of the two failing tests, name the root cause you fixed. Record the change request: did the agent keep the brief's other constraints after the change? If it drifted, which sentence in your redirect would have prevented it? List any hook denials and whether each was correct. Name anything the reviewer agent caught that the developer session missed.

## 7. Follow-Up Hand-Off

TODO: Which `FIXME` or `TODO` did you pick for `ISSUE.md`, and why is it a good first task to delegate? If you assigned it to the cloud agent, what did the session log and draft pull request show?

## 8. Reflection

TODO: Read this journal from start to finish, then answer. What did your configuration prevent? Give evidence: a rule that fired, a hook denial, or a reviewer finding. What did it miss? What would you change first in your configuration for the next feature?
