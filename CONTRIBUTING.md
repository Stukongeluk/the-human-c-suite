# Contributing to The Human C-Suite

Pushback is the point. Every seat ends with *"what am I missing?"* — and the same applies to this repository. Issues, challenges, better evidence, and pull requests are welcome.

## High-value contributions

- **Pushback on advice patterns**: cases where a seat gave weak, unrealistic, or overly soft advice — include the prompt and what a sharp, humane leader should have done instead.
- **Better evidence**: peer-reviewed research, filings, or primary-source company examples (both positive and cautionary) with dated citations.
- **Local legal & social practice**: works council rules, consultation duties, short-time work schemes, or AI-at-work rules in countries not yet covered.
- **New seats at the table**: for example, a humane **CHRO**, **COO**, or **General Counsel** seat that follows the same principles and cross-seat pattern.

## Working with shared files

Files shared across several seats live once in `shared/`, and marked blocks in `shared/blocks/` (evidence and templates that every seat uses). They have two forms, both built by `scripts/layout.py` from the same files:

- **Inside the plugin**, they live once, in the `the-human-c-suite-library` skill, and each seat links to them there (`../the-human-c-suite-library/references/...`). A seat's `evidence.md` and `templates.md` hold a short pointer where a shared block goes. This keeps the plugin under the Claude plugin directory's limit of 500 KiB of text.
- **In the release zips**, each seat is standalone: the shared files it uses (per `shared/manifest.json`) sit in its own `references/`, and the shared blocks are written out in full.

Always edit the canonical copy in `shared/`, never the library, then run:

```bash
python3 scripts/sync_shared.py     # rebuild the library and the seats' block pointers
python3 scripts/validate.py        # check sync, links in both forms, size, JSON and frontmatter
```

When a seat starts using another shared file, add the seat to that file's list in `shared/manifest.json` and link it from the seat as `../the-human-c-suite-library/references/<file>`.

CI runs `python3 scripts/validate.py` on every pull request and fails if the library or a seat has drifted from `shared/`, a link breaks in either form, the plugin grows past 500 KiB of text, or versions disagree across `SKILL.md`, `plugin.json` and `.claude-plugin/marketplace.json`. It also runs Claude Code's plugin directory check in strict mode; `scripts/check_directory_report.py` lets only one warning through, ICON_MISSING. The plugin carries no image: its listing icon is set in the developer portal, and `media/plugin-icon.png` is the file to upload there if it ever needs replacing.

## Evidence & writing standards

- **Cite your sources.** If you add a statistic, study, or company example, link to the primary source and note its year.
- **Keep it plainspoken and sharp.** Avoid corporate jargon and preachiness. Make the humane case with numbers, governance, and real operational detail.
- **Match the format.** Respect short-answer rules, read-only defaults, and privacy boundaries (aggregated people data only).

## Running evals

Before opening a pull request that changes skill behaviour, check that the relevant seat still passes its evals. With Claude Code (note: these are real, billed model runs):

```bash
python3 scripts/run_evals.py the-human-cto -- --allow-tools Write,Edit,Bash
```

The test cases live in `evals/<seat>/`, outside the plugin, so installs stay small and the plugin stays within the Claude plugin directory's file limits. The script copies the seat and its cases into `dist/eval-runs/<seat>/` and runs `claude plugin eval` there; add new cases to `evals/<seat>/`, never inside the skill folder.

You can also try prompts by hand from [examples/test-prompts.md](examples/test-prompts.md).

## Packaging & releases (maintainers)

To test the release zip archives locally (written to `dist/`, which is gitignored):

```bash
python3 scripts/package_skills.py
```

To cut a new release:
1. Bump `"version"` in `.claude-plugin/marketplace.json`, in `plugins/the-human-c-suite/.claude-plugin/plugin.json` and `metadata.version` in each seat's `SKILL.md`, then run `python3 scripts/sync_shared.py` (it writes the library's version).
2. Add a matching `## [X.Y.Z] - YYYY-MM-DD` section to [CHANGELOG.md](CHANGELOG.md).
3. Run `python3 scripts/validate.py --tag vX.Y.Z`.
4. Commit, tag `vX.Y.Z`, and push the tag — GitHub Actions automatically builds the clean `.zip` archives and publishes the GitHub Release.
