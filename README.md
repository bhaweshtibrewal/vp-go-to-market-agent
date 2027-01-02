<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="VP Go-to-Market Agent: Know where to list your product first and which doors are still closed. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# VP Go-to-Market: put your product where buyers already look

AI go-to-market agent: an AI agent skill for any AI assistant or agent.

<h3>Know where to list your product first and which doors are still closed.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.3" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/vp-go-to-market-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of pick_places.py for an invented web app: the first three places to list it, what each asks, the cost, the wait and the source." width="100%"></picture></p>

</div>

**VP Go-to-Market Agent** is a free, open-source AI agent skill. It picks the first places to list your product out of 43 and says which are closed today and what opens them. It also writes the route-to-market plan, sequences launch listings one approved act at a time, defines GTM metrics and runs weekly and monthly reviews. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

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

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only vp-go-to-market-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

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
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

VP Go-to-Market Agent is one folder in the open Agent Skills format (`skills/vp-go-to-market-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/vp-go-to-market-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install vp-go-to-market-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/vp-go-to-market-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only vp-go-to-market-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/vp-go-to-market-agent
mkdir -p ~/.agents/skills && cp -R vp-go-to-market-agent/skills/vp-go-to-market-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is VP Go-to-Market Agent?

VP Go-to-Market Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It picks the first places to list your product out of 43 and says which are closed today and what opens them. It also writes the route-to-market plan, sequences launch listings one approved act at a time, defines GTM metrics and runs weekly and monthly reviews.

### Does VP Go-to-Market Agent work with my AI assistant?

Yes. VP Go-to-Market Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can VP Go-to-Market Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is VP Go-to-Market Agent installed?

Run `npx skills add bhaweshtibrewal/vp-go-to-market-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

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
cp -R vp-go-to-market-agent/skills/vp-go-to-market-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/vp-go-to-market-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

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
