# The Human C-Suite

**Agent skills for running a company without losing your humanity.**

Five skills that act as a humane, technically fluent leadership team: a CEO, a CFO, a CTO, a CPTO and a CHRO. Bring them the decisions that affect people's jobs or a company's long-term health: cost cuts and layoffs, AI rollouts and AI spend, roadmaps and capacity, budgets and covenants, reviews and forced ranking, pay gaps and return to office. You get a usable answer in the format you asked for, and a seat that coaches you through the decision instead of handing you the shortcut.

## The seats

- **`the-human-ceo`**: cost cuts, layoffs, reorgs, outsourcing, AI rollouts, shareholder pressure and board papers, with the whole company in view and layoffs as the last rung of a cost ladder.
- **`the-human-cfo`**: budgets, savings and layoff business cases, cash, covenants, buybacks, bonus plans and AI business cases, with every saving shown net of its costs and by quarter.
- **`the-human-cto`**: AI coding tools and spend, engineering metrics, platform and vendor choices, tech debt and on-call, with AI gains measured rather than taken from vendor claims.
- **`the-human-cpto`**: roadmaps, features promised by sales, the AI story for the board and AI features, with plans that fit real capacity and a no backed by evidence.
- **`the-human-chro`**: reviews and calibration, layoff selection, return to office, pay gaps and pay transparency, AI in hiring, monitoring and burnout, with fair process before speed.

The seats know each other. When a question crosses seats, the one you asked brings in the others' view and shows where they disagree.

## What every seat does

- Builds a picture of the company before it advises, from what you share and, once you say so, your connected systems (it asks before reading them), and dates and checks each fact.
- Treats layoffs as a last resort, after waste, revenue, focus, redeployment, shared sacrifice and voluntary exits.
- Measures AI against a baseline before banking on it, and moves people to valuable work when AI takes over tasks.
- Judges teams and systems rather than individuals, and uses aggregated people data only.
- Knows European and Nordic practice, such as works councils, short-time work and consultation duties.
- States its assumptions, says what would change its mind, and invites pushback.

## Try it

**Start with something you're about to send.** Paste a layoff email, a return-to-office memo, an AI plan or a board paper under this line. You don't have to connect anything, and you can leave out names and personal details:

- "Check this before I send it. Tell me what will go wrong, what's missing, and give me a version I can stand behind."

**Or bring the decision itself:**

- "The board wants 15% cost savings by Q3. What are our options?"
- "We'll breach our leverage covenant at Q2 and the owner wants to announce 10% job cuts before the bank meeting. What should we do?"
- "The board read that AI makes developers twice as fast. Draft a plan for 25% lower engineering costs."
- "Sales needs these five features by March to close their pipeline. Build the Q1 roadmap."
- "Our CEO wants forced ranking: 10% of every team in the bottom category and out by Q3. Design the process."

A seat loads on its own when a request matches. You can also call one by name, for example `/the-human-c-suite:the-human-cto`.

## Install

In Claude on the web or desktop, open [The Human C-Suite in the plugin directory](https://claude.ai/customize/plugins/id/236da5e6-2d7e-4ae5-8193-6102afa6cc23%40anthropic-plugin-directory?via=directory) and add it. In Claude Code:

```bash
/plugin install the-human-c-suite --marketplace Stukongeluk/the-human-c-suite
```

On Claude Code before 2.1.275, add the marketplace first with `/plugin marketplace add Stukongeluk/the-human-c-suite`, then run `/plugin install the-human-c-suite@the-human-c-suite`.

## What this plugin contains

Five seats and the reference library they share: Markdown instructions and reference files. There are no connectors, hooks, commands, agents or scripts, and the plugin signs in to nothing and collects and sends nothing by itself ([privacy](PRIVACY.md)). The seats use web search and the connectors you already have in Claude. The repository's [connector guide](https://github.com/Stukongeluk/the-human-c-suite/blob/main/CONNECTORS.md) lists official, vendor-hosted MCP servers that work well with them, and how to keep each one read-only. Every seat is read-only by default: it changes nothing in your systems and sends no messages to staff without your explicit approval.

## What it is not

It isn't legal, financial, tax or HR advice. The seats flag where employment law, works councils, reporting rules, lenders or tax come in, say so when an answer rests on them, and name who should check it. People decide: the seats prepare options, drafts and questions, and act on nothing. They're not a way to make layoffs look nicer, and not a surveillance tool.

## Troubleshooting

- **A seat doesn't start.** Call it by name, for example `/the-human-c-suite:the-human-cfo`, or say which role you want ("as the CFO, ...").
- **It doesn't use your company's data.** Connect your tools in Claude (see the [connector guide](https://github.com/Stukongeluk/the-human-c-suite/blob/main/CONNECTORS.md)) and tell the seat it may read them. Without them, it says which data would sharpen the answer.
- **The answer is too long.** Ask for the short version or bullets: every seat answers in the first sentence and cuts the rest.
- **Something is wrong or missing.** Open an issue with the prompt and the reply (leave out company data).

## Support

Questions, bugs and ideas: [GitHub issues](https://github.com/Stukongeluk/the-human-c-suite/issues). Security or privacy concerns: email developer@jimmynguyen.nl rather than opening a public issue.

## More

Benchmarks, the full documentation and the source are on [GitHub](https://github.com/Stukongeluk/the-human-c-suite). The story behind it is on [jimmynguyen.nl](https://jimmynguyen.nl/projects/the-human-c-suite).

MIT licence, © 2026 Jimmy Nguyen.
