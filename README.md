<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="VP Go-to-Market Agent: Know where to list your product first and which doors are still closed. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# VP Go-to-Market: put your product where buyers already look

AI go-to-market agent: an AI agent skill for Claude, ChatGPT and Gemini. Works in Claude Code, Codex, Cursor and GitHub Copilot too.

<h3>Know where to list your product first and which doors are still closed.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.2" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/vp-go-to-market-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of pick_places.py for an invented web app: the first three places to list it, what each asks, the cost, the wait and the source." width="100%"></picture></p>

</div>

**VP Go-to-Market Agent** is a free, open-source AI agent skill. It picks the first places to list your product out of 43 and says which are closed today and what opens them. It also writes the route-to-market plan, sequences launch listings one approved act at a time, defines GTM metrics and runs weekly and monthly reviews. It works in any agent that loads the open Agent Skills format: Claude Code and the Claude apps, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>The number that opens a door</h3>

<img align="right" src="assets/row-1.svg" alt="The number that opens a door: a captured run" width="470">

It names the stores that would refuse you today and what they want to see first.

<br clear="all">

<h3>Rules that surprise people</h3>

<img align="right" src="assets/row-2.svg" alt="Rules that surprise people: quoted from the worked example" width="470">

Each place has its own rule, with the page it was read on and the day.

<br clear="all">

<h3>A test has a stop rule</h3>

<img align="right" src="assets/row-3.svg" alt="A test has a stop rule: quoted from the worked example" width="470">

Each experiment states its hypothesis, its smallest sample and the date it stops.

<br clear="all">

**What it won't do:** researching competitors (use the [Market Research Analyst Agent](https://github.com/bhaweshtibrewal/market-research-analyst-agent)) or running one channel's daily work (use the [Demand Generation Manager Agent](https://github.com/bhaweshtibrewal/demand-generation-manager-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

### Where to list first, and which doors are still closed

43 places, each with its own rule, cost and the day the rule was read. Part of a captured run of `pick_places.py`:

```text
$ python3 pick_places.py --product web-app --tools "slack gmail zapier" --users 4 --months 2
5 places to list in now, in this order

1. Google Workspace Marketplace (inside a tool): your buyer already has gmail open.
   Needs: a store listing and set up sign-in. Review takes several days.
   Cost: not stated on the page. Wait: about 7 days.
   https://developers.google.com/workspace/marketplace/about-app-review (read 2026-12-31)
...
Closed today. Opens when:
- Slack Marketplace: you have 10 users outside your own (now 4)
```

The number that opens a door is often the best goal for the month.

- **Where to list.** `scripts/pick_places.py` picks up to eight of 43 places, two launches at most, by product, by the tools your buyer uses and by what you can meet today.
- **One text for every form,** and the rules that surprise people, in `references/where-to-list.md`.
The VP Go-to-Market agent decides how buyers find and try your product, then keeps the plan honest.

1. **Motion choice.** Product-led, sales-led or community-led, from the price point, the buyer and time to value.
2. **Route-to-market plan.** An ICP paragraph, then channels in order with an owner, evidence, a first step and a budget line for each.
3. **Launch sequencing.** Listings and directories in order, one approved public act at a time, each proven live.
4. **Task briefs.** Small tasks with one owner and a clear done condition for strategy, partnerships and research.
5. **Reviews.** Checks every output for sources, fresh channel rules and true claims.
6. **Metrics and experiments.** Funnel and GTM KPI definitions, and experiment cards with a hypothesis, minimum sample and stop date. Targets wait for real data.
7. **Reports and decisions.** A weekly review, a monthly report and a short decision list for the owner.
8. **Distribution beside every build.** Each build item gets a distribution item. Channels inside tools users
   already open (marketplaces and registries) are weighed before owned audience.

It writes Markdown files in your project. It never posts or submits anything without the owner's go.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/vp-go-to-market-agent
cd vp-go-to-market-agent/skills/vp-go-to-market-agent
python3 scripts/pick_places.py --product web-app --tools "slack gmail zapier" --users 4 --months 2 | head -14
python3 scripts/pick_places.py --product web-app --tools "slack gmail zapier" --users 4 --months 2 | grep -A 1 "Closed today"
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/vp-go-to-market-agent
```

It works as a Claude skill and a Claude Code plugin. The routes for ChatGPT, Gemini, Codex, Cursor, GitHub Copilot
and local agents are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any MCP client (Claude Code, Claude Desktop, Cursor, Codex,
Gemini CLI and more) with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
claude mcp add vp-go-to-market -- npx -y bhaweshtibrewal-crew --only vp-go-to-market-agent
# the whole crew
claude mcp add crew -- npx -y bhaweshtibrewal-crew
```

Setup lines for other clients are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

The skill works first and sets up later. It asks three things (what it is, which tools the buyer uses, how many use it now) and
answers with places. It can save your answers in `.crew/vp-go-to-market-agent.md`, next to `.crew/profile.md` (shared by every crew member), after
you agree. Say "reconfigure" later to change them. No secrets are stored, only environment variable names.

## How it works

1. The skill is one folder: `skills/vp-go-to-market-agent/SKILL.md` plus 4 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is plain Markdown: no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Work in short, plain sentences.
- Ask only what you need. If the user gave enough, go ahead and say what you assumed.
- Never invent facts, numbers, customers or results. A missing figure is written `[DATA_NEEDED]`.
- Check what is live before planning. Plans built on stale notes fail.
- Define each metric before anyone sets a goal for it. Goals wait for four weeks of actual numbers. The owner sets them.
- Any public act (a listing, a post, a form, a profile) needs the owner's explicit go for that exact act.
- Never write the brand's positioning. Ask a product marketing manager for the words.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Plan our launch month. Which channels go first?"
- "We are listed nowhere. Which directories and marketplaces do we start with?"
- "Turn this growth goal into tasks for the team."
- "Check our strategy lead's channel list before it goes to the founder."
- "Write this week's GTM review."
- "Define the funnel metrics we should track."

## Example prompts

```text
We launch a developer tool for log search next month. Write the route-to-market plan and the first week's tasks.

Here is the strategist's channel plan: <paste>. Review it before I see it.

Write this week's GTM review. Sign-ups and listing status are in data/gtm.csv.

Our product costs 40 a month and teams sign up on their own. Product-led or sales-led? Show the signals.
```

</details>

<details>
<summary><b>Use it with Claude, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents</b></summary>

## Use it with

VP Go-to-Market Agent is one folder in the open Agent Skills format (`skills/vp-go-to-market-agent/SKILL.md`), so any agent that loads that format can use it as a skill. The routes below follow each tool's own docs. This repo's CI checks the format with the Agent Skills validator.

| Where | How to add it | Docs |
|---|---|---|
| Claude Code | Run `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install vp-go-to-market-agent@bhaweshtibrewal` or copy `skills/vp-go-to-market-agent/` into `~/.claude/skills/` | [Skills](https://code.claude.com/docs/en/skills) |
| Claude apps (web, desktop, mobile) | Zip `skills/vp-go-to-market-agent/` and upload it as a skill, with code execution on | [Using skills](https://support.claude.com/en/articles/12512180-using-skills-in-claude) |
| Claude API | Upload the folder with the Skills API (`/v1/skills`) | [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) |
| ChatGPT (Business, Enterprise, Healthcare and Edu) | Skills, then Add, then Upload from your computer | [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| ChatGPT (other plans) | Add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file | n/a |
| Gemini app (web, Mac, mobile; 18 or over) | Upload `SKILL.md`, the folder or a `.zip` of it on the Skills page | [Skills for Gemini Apps](https://support.google.com/gemini/answer/17094296) |
| Codex (CLI, IDE extension, app) | Copy the folder into `.agents/skills/` in the repo or `~/.agents/skills/` | [Codex skills](https://learn.chatgpt.com/docs/build-skills) |
| Antigravity and Gemini CLI | Copy the folder into `.agents/skills/` in the workspace or `~/.agents/skills/` | [Antigravity skills](https://antigravity.google/docs/skills), [Gemini CLI skills](https://geminicli.com/docs/cli/skills/) |
| Cursor (now Grok Build) | Copy the folder into `.agents/skills/` or `~/.cursor/skills/` | [Skills](https://docs.grok.com/build/agents-window/skills) |
| GitHub Copilot (VS Code, CLI, cloud agent, JetBrains) | Copy the folder into `.github/skills/`, `.agents/skills/` or `~/.copilot/skills/` | [About agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Windsurf (now Devin Desktop) | Copy the folder into `.agents/skills/` or `~/.agents/skills/` | [Skills](https://docs.devin.ai/desktop/cascade/skills) |
| OpenCode, goose and other local agents | Copy the folder into `.agents/skills/` or `~/.agents/skills/`; on a local model run `ollama launch opencode` | [OpenCode skills](https://opencode.ai/docs/skills/), [goose skills](https://goose-docs.ai/docs/guides/context-engineering/using-skills), [Ollama](https://docs.ollama.com/integrations) |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions | [AGENTS.md](https://agents.md) |

One copy into the shared `.agents/skills/` folder serves Codex, Antigravity, Gemini CLI, GitHub Copilot, Devin Desktop, OpenCode and goose:

```bash
git clone https://github.com/bhaweshtibrewal/vp-go-to-market-agent
mkdir -p ~/.agents/skills && cp -R vp-go-to-market-agent/skills/vp-go-to-market-agent ~/.agents/skills/
```

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is VP Go-to-Market Agent?

VP Go-to-Market Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It picks the first places to list your product out of 43 and says which are closed today and what opens them. It also writes the route-to-market plan, sequences launch listings one approved act at a time, defines GTM metrics and runs weekly and monthly reviews.

### Is VP Go-to-Market Agent a Claude skill?

Yes. VP Go-to-Market Agent is a Claude skill in the open Agent Skills format: Claude Code, the Claude apps and the Claude API all load `SKILL.md` folders. It also installs as a Claude Code plugin from the crew marketplace.

### Does VP Go-to-Market Agent work with ChatGPT and Gemini?

Yes. ChatGPT Business, Enterprise, Healthcare and Edu workspaces can upload it as a skill. The Gemini app (web, Mac and mobile, signed in, 18 or over) takes a `SKILL.md`, folder or `.zip` upload. On other ChatGPT plans, add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file. Every route is under [Use it with](#use-it-with).

### Does VP Go-to-Market Agent work with Codex, Cursor, GitHub Copilot or Gemini CLI?

Yes. Each of them loads Agent Skills folders, per its own docs. Copy `skills/vp-go-to-market-agent/` into `.agents/skills/` in your project, or into `~/.agents/skills/` for every project. Cursor is now called Grok Build, and Gemini CLI is being replaced by Antigravity, which reads the same folder. Any other coding agent can follow `AGENTS.md`.

### Can VP Go-to-Market Agent run with a local model?

Yes, through a local agent that loads skills, such as OpenCode or goose. Copy the folder into `~/.agents/skills/`, then start the agent on a local model, for example with `ollama launch opencode`.

### How is VP Go-to-Market Agent installed?

Run `npx skills add bhaweshtibrewal/vp-go-to-market-agent`. The other routes are under [Install](#install): the Claude Code plugin marketplace, a manual copy or `AGENTS.md`.

### Is VP Go-to-Market Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install vp-go-to-market-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/vp-go-to-market-agent
/plugin install vp-go-to-market-agent@vp-go-to-market-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/vp-go-to-market-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/vp-go-to-market-agent
cp -R vp-go-to-market-agent/skills/vp-go-to-market-agent ~/.claude/skills/
```

For one project only, copy into `<project>/.claude/skills/` instead.

### 5. Codex, Gemini CLI, Cursor, Copilot and other agents

Copy `skills/vp-go-to-market-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The route for each
tool is under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/vp-go-to-market-agent/SKILL.md          the workflow (Agent Skills format)
skills/vp-go-to-market-agent/references/       playbooks, templates and checklists
AGENTS.md                         the same workflow for other agents
tests/                            plain-assert tests (python3 tests/run_all.py)
skills/vp-go-to-market-agent/scripts/pick_places.py   the first places (eight at most) and the closed doors
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
gitleaks detect --source .
python3 tests/run_all.py   # the tests: standard library only, no network
pip install skills-ref && agentskills validate skills/vp-go-to-market-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/vp-go-to-market-agent/issues/new?template=agent-got-it-wrong.yml&agent=VP%20Go-to-Market%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/vp-go-to-market-agent/edit/main/skills/vp-go-to-market-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

VP Go-to-Market Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
