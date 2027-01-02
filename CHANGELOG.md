# Changelog

All notable changes to VP Go-to-Market are listed here. Versions follow semantic versioning.

## v0.5.4

- Fixed: `--cash` counts for all listings together now. Before, each price was compared with the whole amount: with `--cash 99` both the Apple App Store ($99) and Google Play ($25) were open.
- Fixed: a row you add to your copy of `places.csv` is found in any case. Before, a tool written as "Trello" was never matched and the script said there was no store for it.
- Fixed: a closed door said "is 5 months old (now 5)" for 4.6 months. It shows 4.6 now.
- Fixed: `--top 0` said that no place is open. It asks for 1 or more now.

## v0.5.3

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.5.2

- The page has a new title: "VP Go-to-Market: put your product where buyers already look". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.1

- Fixed: `pick_places.py` filled a short list with up to five launch sites, against its own limit of two. The other launches now wait under "After these", even when the list stays short.
- Fixed: an MCP server now gets the Claude and ChatGPT directories without `--tools`, because that is where it runs.

## v0.5.0

- New `references/places.csv`: 43 stores, registries, launch sites, directories and review sites with cost, what they ask, wait, source and the day it was read.
- New `scripts/pick_places.py`: gives the first eight places for your product and the tools your buyer uses. It names the doors that are closed today and the number that opens them.
- New `references/where-to-list.md`: the order, the rules that surprise people, one text for every form and a log.
- The default is one founder with no team and no budget. Task briefs and reviews moved to the references.
- The worked example starts with one founder's month. The small team's quarter follows. Tests run in CI.

## v0.4.0

- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `vp-go-to-market-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
- Upgraded after the crew review: new workflow steps, references, a worked example and named hand-offs.
