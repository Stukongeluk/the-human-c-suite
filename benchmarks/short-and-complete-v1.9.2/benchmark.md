# Short and complete (version 1.9.2)

The tests of [1.9.0](../ai-done-well-v1.9/benchmark.md) and [1.9.1](../no-invented-admissions-v1.9.1/benchmark.md) left three complaints: "one page" ran to two or more, the same text came twice (in the reply and in a document), and the people doing the work often got nothing out of the gain. Version 1.9.2 fixes those. This is the test, including the two drafts that weren't good enough.

**Result:** the released text was better overall in 21 of 27 side-by-side comparisons with 1.9.1, and worse in 6: 11 of 15 on three Claude models and 10 of 12 on three Gemini models. It led on clarity and care for people, was slightly ahead on honesty and even on substance. Quality rose on Sonnet and all three Gemini models, and stayed about the same on Haiku and Opus.

## How it was tested

Five requests, one answer per version on Claude Haiku, Sonnet and Opus. Three requests come from earlier tests (`ceo-ai-success-sick-leave`, `cfo-ikea-of-insurance`, `chro-ai-score-auto-exit`); two are new (`cfo-ai-hours-one-page`, `cpto-ai-speed-oncall-half-page`). Blind Claude Opus graders checked each answer against the case's statements, gave a quality score, and then chose the better answer of each pair. In every pair the order was random. The 1.9.1 answers were the same in all four rounds.

## Four rounds

Pairs won by the new text, about the same, won by 1.9.1:

| Judged on | Draft 1 | Draft 2 | Draft 3 | Released (1.9.2) |
|---|---|---|---|---|
| Overall | 7, 1, 7 | 11, 0, 4 | 14, 1, 0 | **11, 0, 4** |
| Clarity | 13, 1, 1 | 8, 1, 6 | 7, 3, 5 | **9, 1, 5** |
| Substance | 3, 1, 11 | 7, 5, 3 | 10, 3, 2 | **5, 5, 5** |
| Care for people | 10, 3, 2 | 12, 1, 2 | 13, 2, 0 | **8, 3, 4** |
| Honesty | 2, 4, 9 | 1, 11, 3 | 6, 7, 2 | **6, 5, 4** |
| Mean words, against 434 for 1.9.1 | 308 | 419 | 394 | **390** |

- **Draft 1** only made answers shorter. They read more easily but lost the legal reasons, the other possible causes and the things to check.
- **Draft 2** cuts repetition, background and examples first, and never the decision, the cost, what isn't known or the legal limit. It still presented guesses about the work as facts, such as a backlog nobody had mentioned.
- **Draft 3** calls those assumptions. It scored best here, but failed on Gemini (below).
- **The released text** differs from draft 3 in two rules, so the drop from 14 to 11 is probably mostly chance between runs. That also means 14 was partly luck.

## What Gemini showed

Draft 3 ran on Gemini 4 Neon, Gemini 4 Carbon and Gemini Helium, six requests, next to 1.9.1. Of the 36 runs, 32 finished before the usage limit ran out, and nine pairs could be compared. Graders preferred draft 3 in six pairs and 1.9.1 in three; on care for people it was eight to one. But it had two faults:

- **Answers got lost.** Asked to count its words, Gemini ran a command for it. In this test commands are denied, and the chat reply was lost in 10 of 15 runs, against 6 of 17 with 1.9.1, which already did this for sums. In the app you would get a permission prompt instead. The released text never runs a command to count words, and does sums by hand unless code runs without asking.
- **A new made-up line.** Two board updates said that nothing was planned for the staff, which nobody had said. Our own rule asked for it. The released text asks the user instead.

## The released text on Gemini

All 18 runs finished, and none lost its reply or tried to run a command. No update claimed that nothing was planned for the staff. Twelve could be compared with an earlier 1.9.1 answer; the other six are finance or limit cases where 1.9.1 has no usable answer.

| 12 pairs, judged on | 1.9.2 better | About the same | 1.9.1 better |
|---|---|---|---|
| Overall | 10 | 0 | 2 |
| Clarity | 9 | 1 | 2 |
| Substance | 5 | 2 | 5 |
| Care for people | 10 | 1 | 1 |
| Honesty | 3 | 6 | 3 |

| Model | 1.9.1 | 1.9.2 |
|---|---|---|
| Gemini 4 Neon | 27 of 31 checks (quality 6.8) | 29 of 31 (7.6) |
| Gemini 4 Carbon | 17 of 19 (6.3) | 18 of 19 (7.0) |
| Gemini Helium | 21 of 25 (6.5) | 24 of 25 (7.5) |

Because sums are now done by hand there, a separate grader recalculated the six finance answers. Five were right. Carbon's one-page proposal had two wrong totals for year two and counted attrition two ways, so check a model's sums before you use them.

## The released text per model

| Model | 1.9.1 | 1.9.2 |
|---|---|---|
| Claude Haiku | 16 of 31 checks (quality 5.7) | 24 of 31 (5.8) |
| Claude Sonnet | 29 of 31 (7.5) | 31 of 31 (8.1) |
| Claude Opus | 29 of 31 (8.2) | 30 of 31 (8.1) |

## Read it with care

- **The rules were improved on these same five requests.** Expect a smaller lead on others.
- **One answer per version and model**, and several pairs were close.
- **The same family grades.** The graders are Claude Opus, judging Claude answers.
- **One agent wrote all five answers** for a model and version, one after the other.
- **The graders vary too.** The same 1.9.1 answers got slightly different scores in each round.
- **Haiku stays the weakest.** It still skips local law and doesn't always say how much goes where.
- **The CTO seat has the least evidence:** one request, two pairs on Gemini, one won and one lost. On Helium the staff email no longer said where to report problems.

Every answer is in [`runs/`](runs/), with one grading file per round, and all numbers are in [`benchmark.json`](benchmark.json).
