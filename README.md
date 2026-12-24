# GitHub Issue Summariser: Agent with MCP

An agent that summarises a GitHub repository's open issues. Built with **Microsoft Agent Framework** and **Microsoft Foundry**, and connected to GitHub through the **Model Context Protocol (MCP)**.

## How it works

```text
main.py -> Agent (Foundry model) -> GitHub MCP server -> Your repository
```

The agent uses GitHub's official MCP server at `https://api.githubcopilot.com/mcp/`. The `X-MCP-Readonly` header limits it to read-only tools, so it cannot change anything.

## Setup

You need Python 3.11 or later, the Azure CLI, and a Microsoft Foundry project with a deployed model. Your Azure account needs the **Foundry User** role on the Foundry resource.

These commands are for Windows PowerShell. Run them from this folder:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
az login
Copy-Item .env.example .env
```

On macOS or Linux, use `source .venv/bin/activate` and `cp .env.example .env` instead.

Then fill in `.env`:

| Setting | Value |
|---|---|
| `FOUNDRY_PROJECT_ENDPOINT` | Your Foundry project endpoint |
| `FOUNDRY_MODEL` | The name of your model deployment, such as `gpt-5.4-mini` |
| `GITHUB_PAT` | Your GitHub personal access token |
| `GITHUB_REPO` | The repository to summarise, as `owner/repo` |

### GitHub token

Create a [fine-grained personal access token](https://github.com/settings/personal-access-tokens) for the repository, with read access to **Contents**, **Issues** and **Pull requests**.

Never commit `.env`, because it holds this token. It is already listed in `.gitignore`.

## Run

```powershell
python main.py
```

Example output (shortened; wording varies):

```text
There are 5 open issues in `owner/repo`:

1. #1 - create_agent.py fails when run from outside the lab folder (bug)
2. #2 - Scripts fall back to a hardcoded Foundry endpoint (bug)
...
```

If the repository has no open issues, the agent says so.

## Customise

- **Use another repository:** change `GITHUB_REPO` in `.env`.
- **Ask something else:** change the text in `agent.run(...)` in `main.py`, for example to summarise open pull requests.

## Presentation

[Microsoft-Agent-Framework-UseCases.pptx](Microsoft-Agent-Framework-UseCases.pptx) covers this project and two related use cases (single agent and multi-agent), with architecture diagrams and code explanations.
