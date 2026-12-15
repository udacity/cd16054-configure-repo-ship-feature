# Configure a Repository for Your Team and Ship a Feature

This repository holds the starter code for the Udacity course project *Configure a Repository for Your Team and Ship a Feature*. You configure an unconfigured Python authentication service for GitHub Copilot, then use that configuration to diagnose failing tests in a pipeline script, build a password utility from a brief, absorb a change of scope, and hand off the next task as an agent-ready issue.

## Getting Started

The project is designed for the Udacity workspace, which has these files loaded. To work on your own machine instead, clone the repository and work in the `starter/` folder. Start with [`starter/INSTRUCTIONS.md`](starter/INSTRUCTIONS.md): it covers setup, every step, the tasks, how to check your work, and how to submit.

```bash
git clone https://github.com/udacity/cd16054-configure-repo-ship-feature.git
cd cd16054-configure-repo-ship-feature/starter
```

## Project Structure

```
cd16054-configure-repo-ship-feature/
├── README.md              ← this file
└── starter/               ← your work goes here
    ├── INSTRUCTIONS.md    ← start here
    ├── src/, tests/       ← the authentication service and its tests
    ├── scripts/           ← the pipeline diagnosis script you finish
    ├── tools/             ← a stand-in for GitHub Copilot CLI
    ├── self-check.py      ← checks the objective parts of your submission
    └── *.md               ← the brief, change request, deny list and templates
```

## Built With

* [GitHub Copilot](https://github.com/features/copilot) - agent mode, custom instructions, skills, custom agents and hooks
* [GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli) - programmatic mode for the pipeline step
* [Context7](https://github.com/upstash/context7) - documentation MCP server
* [pytest](https://docs.pytest.org/) and [uv](https://docs.astral.sh/uv/)

## License

[License](LICENSE.txt)
