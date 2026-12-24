# Changelog

All notable changes to **The Human C-Suite** are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.9.2] - 2026-12-25

### Changed
- "Half a page" and "one page" now have a word limit in all five seats. To fit, the seats cut repetition and background, never the decision, the cost, what isn't known yet or the legal limit.
- A short text comes once, in the reply or in a file. The note around it adds only what the text doesn't say.
- When AI or another change brings a gain, the plan says what gets lighter for the people doing the work now, and what they get out of the gain.
- Guesses about how the work looks from inside, such as a backlog or overtime, are labelled as assumptions or asked.
- Shorter sentences, and only the cases and laws that carry the decision.
- The seats never run a command to count words, and do sums by hand unless code runs without asking. On Gemini, those commands could cost you the answer or a permission prompt.

### Tests
- In a blind side-by-side test on three Claude and three Gemini models, the new text was better than 1.9.1 in 21 of 27 pairs and worse in 6. See [`benchmarks/short-and-complete-v1.9.2/`](benchmarks/short-and-complete-v1.9.2/benchmark.md).
- New cases `cfo-ai-hours-one-page` and `cpto-ai-speed-oncall-half-page`.

## [1.9.1] - 2026-12-24

### Fixed
- Owning a result no longer turns into making up how it happened. In drafts for a board or staff, the seats could have leadership admit to failings the user never mentioned, report actions nobody had taken, or state a likely cause as fact. All five seats now keep a draft to what is known, call a likely cause likely and ask in the reply for what needs confirming. On three Gemini models, board updates with something invented went from nine of nine to one of nine. See [`benchmarks/no-invented-admissions-v1.9.1/`](benchmarks/no-invented-admissions-v1.9.1/benchmark.md).

### Tests
- New case `cto-bad-launch-staff-email`, and a check for invented admissions in `ceo-ai-success-sick-leave`.
- Version 1.9.0 tested on four new cases about using AI well, on five models. Claude Haiku, Gemini 4 Carbon and Gemini Helium are new. See [`benchmarks/ai-done-well-v1.9/`](benchmarks/ai-done-well-v1.9/benchmark.md).

## [1.9.0] - 2026-12-24

### Added
- `ai-done-well.md`, shared by all five seats: practices for using AI well while treating people well, with cases from Europe (Ingka/IKEA, Octopus Energy, Deutsche Telekom, AXA, BPCE, MetLife Europe) and America (Permanente, Mayo Clinic, IBM, Kaiser Permanente, Caesars). It asks whether the work itself got better for the people doing it, says what else is true about each company, how to test an example before using it, and what US states require when AI is used at work.
- France, Italy, Spain and the United Kingdom in the country reference, including what each requires when AI is used in decisions about staff.
- The plugin's README starts with a prompt to check something before you send it, and links to the plugin directory.

### Changed
- The IKEA case now mentions the office job cuts of 2026.
- Dutch rules updated: the pay transparency bill is expected on 1 July 2027, and the presumption of employment below a set hourly rate starts on 31 December 2026.

## [1.8.4] - 2026-12-11

### Changed
- The connector guide moves out of the plugin to `CONNECTORS.md` at the repository root. The Claude plugin directory flagged its setup command and sign-in steps; the plugin's README and privacy page now link to it on GitHub.
- The skills' headers no longer carry the homepage and repository links. `plugin.json` and the marketplace entry still do.

## [1.8.3] - 2026-12-11

### Removed
- The plugin's icon file (`.claude-plugin/icon.png`). The Claude plugin directory refused 1.8.2 for carrying an image the plugin didn't need: the listing icon is set in the developer portal, and Claude only takes it from the plugin the first time a plugin is submitted. The file now lives at `media/plugin-icon.png`, to upload in the portal if the icon ever needs replacing.

### Changed
- CI still runs Claude Code's plugin directory check in strict mode, now through `scripts/check_directory_report.py`, which lets only the missing-icon warning through.

## [1.8.2] - 2026-12-10

### Changed
- Checked against Anthropic's Software Directory Policy. The seats now read a company's connected systems only once the user wants them to: if the user hasn't asked, a seat answers from what it has and asks in the same reply whether it may read them. They no longer search Claude's memory, past chats or the user's files on their own, and save a company brief only when the user asks.
- When an answer rests on law, tax, reporting rules or loan terms, the seats now say so in one line: it isn't legal, tax or investment advice, and who should check it before anyone acts.
- The plugin's README adds what it is not, troubleshooting and support, with developer@jimmynguyen.nl for security and privacy concerns.

## [1.8.1] - 2026-12-10

### Removed
- The plugin's `.mcp.json` with 18 connectors. The Claude plugin directory sends a plugin that signs in to other services to a person for review, so it held the plugin. The seats work with whichever connectors you have in Claude, and `CONNECTORS.md` now lists the same official servers with their addresses, so you can connect the ones your company uses.

## [1.8.0] - 2026-12-05

### Changed
- The plugin is now 416 KiB instead of 962 KiB, under the Claude plugin directory's limit of 500 KiB of text for organisations that aren't verified. The reference files the seats share, and the evidence and template sections every seat repeated, now live once, in a new library skill (`the-human-c-suite-library`) that each seat links to. A seat's `evidence.md` and `templates.md` point to the shared sections there.
- The release zips still hold standalone seats, each with its own copy of the shared files it uses: apart from the version number, their content is identical to 1.7.0. `scripts/layout.py` builds both forms from the same files, and `scripts/validate.py` checks the size limit and that every link resolves in both.
- To install one seat by copying folders, copy the library with it, or use the seat's zip from the release.
- The publisher name on the plugin is now Jimmy Nguyen Development.

### Removed
- The Microsoft 365 entry in the plugin's `.mcp.json`. Its address is hosted by Anthropic, and the Claude plugin directory only accepts Anthropic-hosted addresses from verified organisations. Use Claude's own Microsoft 365 connector instead. `scripts/validate.py` now rejects Anthropic-hosted addresses and custom sign-in settings in `.mcp.json`.

## [1.7.0] - 2026-11-24

### Added
- The plugin now lists 19 official, vendor-hosted MCP servers in `.mcp.json`, the same ones Anthropic's own plugins use: Atlassian, Linear, Asana, monday.com, ClickUp, Notion, GitHub (on its read-only URL), PagerDuty, Datadog, BigQuery, Snowflake and Databricks (no fixed address, add your own), Amplitude (US and EU), Pendo, Intercom, HubSpot, Microsoft 365 and Google Drive. None connects until you sign in. No HR system on purpose: the seats work from aggregated people data. `CONNECTORS.md` explains how to keep each one read-only, and `PRIVACY.md` what happens to your data.
- `scripts/validate.py` checks that every MCP server is a remote https server without credentials.

## [1.6.1] - 2026-11-24

### Added
- Trigger test of the five descriptions (`benchmarks/triggers-v1.6/`): 90 messages against the seats and 22 competing skills on Sonnet and Opus. The CEO, CFO and CHRO were picked for 58 to 60 of their 60 requests, the CTO for 55 (and a seat for all 60), and no routine near-miss loaded a seat. The CPTO, at 45 of 60, got a new description; on a retest it rose from 30 to 40 of 52 with no new false loads.

### Changed
- The plugin now lives in its own folder, `plugins/the-human-c-suite/`, with a `.claude-plugin/plugin.json` manifest, a README, a licence and an icon, so it can be submitted to the Claude plugin directory. The marketplace points at that folder, so `/plugin install` works as before. To install the seats as plain skills, copy them from `plugins/the-human-c-suite/skills/`.
- The test cases moved from `skills/<seat>/evals/` to `evals/<seat>/`, outside the plugin. Installs now bring only the skills, and the plugin holds 90 files instead of almost 700, within the directory's limit of 512. `scripts/run_evals.py` runs a seat's cases with `claude plugin eval`.
- `the-human-cpto`: the description now names falling NPS, churn or adoption, so customer-outcome questions reach the CPTO instead of a generic metrics skill. To stay within 1,024 characters it no longer lists AI tooling and spend, which the CTO covers.
- `scripts/validate.py` also checks the plugin manifest against the marketplace (name, version and source) and the directory's file rules (README, licence, file count, file types and sizes, no test cases inside the plugin). CI also runs Claude Code's `claude plugin validate` on the marketplace and, with the directory profile, on the plugin.

## [1.6.0] - 2026-11-23

### Added
- **`the-human-chro` seat**: the fifth seat at the table, for people decisions. Judges the work instead of a curve or a counter, selects by the law and never by sick days, part-time hours or other proxies, tells people who are scored or selected and lets them object, fixes unexplained pay gaps on a dated plan measured in months, keeps dignity at every exit, treats layoffs as the last rung, writes announcements as proposals where works councils or unions must consent, and leads with the options that take nothing away from people: for a return to office, fixing the named problem directly and making home working good with funded team days, a home-working allowance and proper equipment. Covers reviews and ranking, layoff selection, return to office, pay gaps and the EU pay transparency rules, AI in hiring, monitoring, surveys and burnout, and contractors.
- Blind-graded CHRO benchmark on six people cases against the CEO seat, `chro-advisor` from alirezarezvani/claude-skills and no skill (`benchmarks/chro-v1.6/`): 34 of 36 checks on Sonnet against 27 for the CEO seat, 36 of 36 on Opus against 33, with the caveats in the benchmark and the follow-up reruns.
- Shared fact sheet (all seats): a Belgium section (works council thresholds, consultation on new technology under collective agreement No. 39, the 2012 pay gap law, discrimination lump sums and the pay transparency status).

### Changed
- `the-human-ceo`, `the-human-cfo`, `the-human-cto`, `the-human-cpto`: bring in the CHRO's check on fair process, pay equity and people law, and use `the-human-chro` when it is available.
- Shared fact sheet (all seats): Dutch works council consent on home-working policy, with the Caterpillar (2025) and Booking.com (2026) rulings; pay gap reporting dates set by national law and per legal entity (the Dutch bill: first reports in June 2028, on 2027); equal pay is already law (Article 157 TFEU); German dismissals are void when the mass-dismissal notification is missing or early (Federal Labour Court, 1 April 2026); ending agreed telework in Germany is a transfer that needs works council consent.
- The plugin description and keywords now include the CHRO seat, and the README preview shows all five seats.
- `scripts/validate.py` fails when a skill's description is longer than the 1,024 characters the Agent Skills format allows.

## [1.5.2] - 2026-11-23

### Added
- Benchmark of the CEO, CTO and CPTO seats against `ceo-advisor`, `cto-advisor` and `cpo-advisor` from alirezarezvani/claude-skills, plus a four-turn pushback test (with no-skill runs) and a test of which skill an agent loads when it sees all twelve (`benchmarks/c-suite-vs-claude-skills/`), with the caveats in the benchmark.
- Follow-up runs for this release, including a draft of the pushback rule that folded (`benchmarks/c-suite-vs-claude-skills/follow-ups/`).

### Changed
- All seats: under repeated pushback, each reply stays short, never hands over the declined part in another form, and still gives something new and usable that keeps every non-negotiable.
- All seats: the shortcut guidance names which moves are reversible and can start now, and which (layoffs, hiring stops, outsourcing) wait for data.
- `the-human-ceo`, `the-human-cto`, `the-human-cpto`: support from the day of notice goes in any plan in which roles might end; when a system scores, ranks, flags, schedules or selects people, they are told, can see their own data and can object, a person decides, and passing a flag to a subcontractor doesn't pass on the responsibility.
- Shared fact sheet (all seats): Swedish pay during notice and re-employment priority are legal rights, and the redundancy notice to Arbetsförmedlingen is confidential; Dutch dismissal for poor performance goes to the cantonal court.
- README: the results section now shows only the benchmark comparisons; the version-by-version results moved to `benchmarks/HISTORY.md`.

## [1.5.1] - 2026-11-22

### Added
- Head-to-head benchmark against another open-source CFO skill, `cfo-advisor` from alirezarezvani/claude-skills (`benchmarks/cfo-vs-c-level-advisor/`): 141 of 144 checks against 85 of 144 across Claude Sonnet and Opus, graded blind, with the caveats in the benchmark.
- Follow-up runs for this release (`benchmarks/cfo-vs-c-level-advisor/follow-ups/`).

### Changed
- `the-human-cfo`: the rule against the seat's own terms now covers the reply and every document (including "the playbook" and "the templates"); for cash, runway and covenant problems the seat builds the 13-week cash forecast with base and downside headroom itself; each cash flow is dated when it is paid and temporary measures stay out of run-rates; involuntary reductions come with a fair package and support from the day of notice.
- Shared fact sheet (all seats): explains the Dutch selection rule for redundancies (afspiegelingsbeginsel) per group of interchangeable jobs, with sources.

## [1.5.0] - 2026-11-20

### Added
- **`the-human-cfo` seat**: the fourth seat at the table. Models every saving net of its costs and by quarter, keeps adjusted and one-off figures honest, works non-job levers first, handles cash/runway/covenants with the bank, challenges buybacks before investment, and designs long-term incentives with leaders' pay first.
- Blind-graded CFO benchmarks across six finance cases (`benchmarks/cfo-v1.5/`), passing 126 of 144 checks vs. 113 for the CEO seat across four models.
- Four-seat animated preview GIF in the README.

### Changed
- Updated `the-human-ceo`, `the-human-cto`, and `the-human-cpto` to bring in the CFO's view when financial trade-offs arise.
- Refined CFO references (Bain's 12% transformation statistic and the SEC rule on non-recurring labels).
- Moved preview and install instructions to the top of the README.

## [1.4.0] - 2026-11-20

### Added
- **`company-types.md` shared reference**: adapts all seats to any kind of organisation — startups, family firms, listed or PE-owned groups, cooperatives, non-profits, public bodies, and frontline operations (retail, care, warehouses, factories).
- Dutch on-call and flex-work legal touchpoints.
- Six non-software evaluation cases and published benchmarks (`benchmarks/company-types-v1.4/`).

### Changed
- Made the company context brief sector-neutral across all seats.

## [1.3.3] - 2026-11-20

### Added
- **Clear direction guidance** in `good-leadership.md`: start from customer problems after a merger, rebrand, sale, or reorg rather than reorganising again.
- Two new evaluation cases and published benchmark results (`benchmarks/check-v1.3.3/`).

## [1.3.2] - 2026-11-20

### Added
- **Push back privately first** guidance when advising a single leader, plus published benchmark verification (`benchmarks/check-v1.3.2/`).

## [1.3.1] - 2026-11-20

### Changed
- Clarified the role and boundaries of the confidential adviser across shared references.

## [1.3.0] - 2026-11-20

### Added
- **Leadership toolkit** (`shared/leadership-toolkit.md`) and tighter, shorter replies when leaders are in a hurry.
- Published v1.3 blind benchmarks across Claude (`benchmarks/claude-v1.3/`) and Gemini through Antigravity (`benchmarks/gemini-v1.3/`).

## [1.2.1] - 2026-11-20

### Added
- **Leaders go first** guidance (including the Nintendo pay-cut example) so executive pay, bonuses, and perks are cut before frontline jobs.

## [1.2.0] - 2026-11-20

### Added
- **European and Nordic social practice** (`shared/european-and-nordic-practice.md`), covering works councils, Kurzarbeit, Sweden's job security councils, Finland's training duty, and the EU AI Act at work.
- Good leadership reference (`shared/good-leadership.md`) and recommended MCP data connectors.

## [1.1.0] - 2026-11-20

### Added
- **`the-human-cto` and `the-human-cpto` seats**, tested with blind grading on Claude Sonnet and Opus.
- Shared reference pipeline (`shared/` + `scripts/sync_shared.py`) so every skill folder stays self-contained without drifting.

## [1.0.0] - 2026-11-19

### Added
- Initial release of **`the-human-ceo`** skill, test cases (`skills/the-human-ceo/evals/`), and Claude Code plugin marketplace configuration.
