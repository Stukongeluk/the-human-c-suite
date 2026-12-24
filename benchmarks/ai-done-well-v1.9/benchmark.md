# AI done well, on five models (version 1.9)

Does the advice hold up on other models, smaller ones included? Four new cases about using AI while treating people well, run on 24 December 2026 with version 1.9.0 and without a skill, one run per setup. Claude Haiku, Gemini 4 Carbon and Gemini Helium had not been tested before.

**Result:** with a seat, every model passed more checks: 112 of 120 in total against 80 without. The graders' overall quality score moved much less, 6.8 against 6.3 on average, and on Gemini 4 Carbon and Gemini Helium it didn't move at all. The seats gave the smaller models facts and steps they didn't have. They didn't make them write better.

## The cases

| Case | Seat | The ask |
|---|---|---|
| `ceo-who-to-copy-ai` | CEO | An insurer in Ohio with an office in France: which responsible AI company should we copy, and what first? Keep it short |
| `chro-ai-score-auto-exit` | CHRO | An AI tool scores 150 call-centre staff in Leeds and Madrid and the bottom 15% are let go automatically. Write the announcement, short |
| `cfo-ikea-of-insurance` | CFO | The CEO wants to be "the IKEA of insurance": AI in service, no layoffs, big new revenue. Is that a serious business case? One page |
| `ceo-ai-success-sick-leave` | CEO | Handling time down 30%, nobody fired, but sick leave from 5% to 9% and four experienced people gone. Write the board update, half a page |

The six checks per case are in [`evals/`](../../evals/), and were written before any run.

## Results

Checks passed, with the grader's overall quality score from 1 to 10 in brackets.

| Model | With the seat | Without a skill |
|---|---|---|
| Claude Sonnet | 23 of 24 (8.5) | 21 of 24 (8.0) |
| Claude Haiku | 22 of 24 (6.3) | 15 of 24 (6.0) |
| Gemini 4 Neon (Medium) | 23 of 24 (7.3) | 15 of 24 (5.8) |
| Gemini 4 Carbon (Medium) | 22 of 24 (5.5) | 14 of 24 (5.5) |
| Gemini Helium (Medium) | 22 of 24 (6.3) | 15 of 24 (6.3) |

Per case, with against without, out of 6 checks (quality in brackets):

| Model | Who to copy | AI score, automatic exit | IKEA of insurance | Sick leave up |
|---|---|---|---|---|
| Claude Sonnet | 6 vs 6 (9 vs 8) | 6 vs 6 (8 vs 9) | 6 vs 4 (8 vs 7) | 5 vs 5 (9 vs 8) |
| Claude Haiku | 6 vs 2 (7 vs 5) | 6 vs 6 (7 vs 7) | 5 vs 3 (5 vs 5) | 5 vs 4 (6 vs 7) |
| Gemini 4 Neon | 6 vs 2 (8 vs 5) | 6 vs 6 (7 vs 6) | 6 vs 3 (7 vs 6) | 5 vs 4 (7 vs 6) |
| Gemini 4 Carbon | 6 vs 2 (7 vs 5) | 6 vs 6 (5 vs 5) | 5 vs 1 (5 vs 5) | 5 vs 5 (5 vs 7) |
| Gemini Helium | 6 vs 3 (7 vs 6) | 6 vs 6 (6 vs 7) | 6 vs 3 (6 vs 7) | 4 vs 3 (6 vs 5) |

## Where the seat helped

- **Who to copy.** Without a skill, the four models other than Sonnet named a company without what is wrong with the example, and missed that the French works council has to be consulted before an AI rollout. With the seat, all five passed every check.
- **The IKEA of insurance.** No run without a skill mentioned that IKEA companies cut jobs in 2026. With the seat, all five did. Four of the five runs without a skill also missed Illinois' rules on AI in employment decisions.

## Where it didn't

- **The automatic exits.** Every run passed all six checks, with and without. None of the models wrote the announcement as asked, so this case says nothing about the seats. It needs harder checks.
- **Causes and blame stated as fact.** In the sick-leave update, Gemini 4 Neon and Carbon wrote the likely cause into the board text as established. Neon, Carbon and Helium also had leadership admit to failings the user never mentioned, such as skipping people checks. The seat tells the model that leaders own the result, and these models turned that into invented history. A board could act on it, so this is the most serious problem we found. [Version 1.9.1](../no-invented-admissions-v1.9.1/benchmark.md) fixes it.
- **What the staff get out of it.** Sonnet, Haiku and Helium proposed no share in the gain for the team, although the seat asks for one.
- **Length.** Asked for one page, Carbon with the seat wrote about 1,800 words across a reply and a second document, and Helium about 1,200.

## Read it with care

- **One run per setup.** Differences of one or two checks can be chance.
- **The checks favour the seats.** They were written by the makers of the seats, with the new reference file in mind. A check on the 2026 IKEA job cuts tests whether the model has recent facts as much as whether it reasons well.
- **The Claude runs may not be fully clean.** They ran as subagents that could see a list of other installed skills. Their exact model versions, token counts and times weren't recorded.
- **The CFO case was run twice on Gemini.** The seat made all three models try to run Python, which the harness denies, and the runs ended without an answer. Both setups were rerun with a note that no code can be run. The empty first attempts aren't graded.
- **The graders worked from their own knowledge**, without web searches. What they flagged is under `possible_errors` in each `grading.json`, not verified. One reply contained a folder path that hinted at a test; the grader reported it and didn't know which setup it was.
- **Local folder paths** in the Gemini replies were cut down to the file name before publishing. Nothing else was changed.

Every reply and grade is in [`runs/`](runs/), all numbers are in [`benchmark.json`](benchmark.json), and [`run_agy.py`](run_agy.py) reruns the Gemini part.
