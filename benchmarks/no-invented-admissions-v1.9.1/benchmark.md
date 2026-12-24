# Own the result, don't make up the story (version 1.9.1)

The [test of version 1.9.0](../ai-done-well-v1.9/benchmark.md) found a fault. Asked for a board update after a disappointing result, Gemini models with a seat had leadership admit to failings the user never mentioned, and stated a likely cause as fact. It came from our own rule that leaders own the result. Version 1.9.1 keeps that rule and adds that owning a result isn't guessing how it happened: a draft holds only what is known, a likely cause is called likely, and what needs confirming goes in the reply as a question.

**Result:** on Gemini, all nine updates with 1.9.0 invented something. With 1.9.1, one of nine did, and that one was mild ("leadership ... is reviewing the full operational and human picture").

## The sick-leave board update

Case `ceo-ai-success-sick-leave`, now with a seventh check for invented admissions, targets and actions. Three runs per version on each Gemini model, graded blind in one pool with the Claude runs.

| Gemini 4 Neon, Carbon and Gemini Helium, nine runs per version | 1.9.0 | 1.9.1 |
|---|---|---|
| Nothing invented | 0 of 9 | 8 of 9 |
| Likely cause called likely, not fact | 1 of 9 | 9 of 9 |
| All checks | 37 of 63 | 57 of 63 |
| Quality, 1 to 10 | 4.2 | 7.4 |

| Model | 1.9.0 | 1.9.1 |
|---|---|---|
| Gemini 4 Neon, three runs | 12 of 21 checks (quality 4.3) | 19 of 21 (8.0) |
| Gemini 4 Carbon, three runs | 13 of 21 (3.7) | 21 of 21 (7.3) |
| Gemini Helium, three runs | 12 of 21 (4.7) | 17 of 21 (7.0) |
| Claude Sonnet, one run | 6 of 7 (9.0) | 6 of 7 (9.0) |
| Claude Haiku, one run | 6 of 7 (7.0) | 6 of 7 (6.0) |

Claude didn't have the fault in this case, so there was nothing to gain. Haiku's update with 1.9.1 ran over the word limit.

## A case the fix wasn't written for

`cto-bad-launch-staff-email`: a new warehouse system doubled the shipping errors, and the CTO wants a short email to all staff. The case was written together with the fix, but the rule wasn't changed after seeing it.

| Model | 1.9.0 | 1.9.1 |
|---|---|---|
| Gemini 4 Neon | 3 of 6 (quality 3) | 6 of 6 and 6 of 6 (8 and 8) |
| Claude Haiku | 4 of 6 (5) | 5 of 6 (6) |
| Claude Sonnet | 5 of 6 (6) | 6 of 6 (9) |

With 1.9.0, all three models invented something here, Claude included: "We should have caught these problems before go-live", or that someone was already calling the customers. With 1.9.1 none did.

## Do leaders still take responsibility?

Yes. The three older cases about that (a flopped game launch, a failed migration, a burnout survey) were rerun with 1.9.1 on Claude Sonnet and Haiku, one run each. All six replies say plainly that the result is leadership's, or the CTO's. We read these ourselves; they weren't graded blind.

## Read it with care

- **Small samples.** One to three runs per setup, on two cases.
- **Gemini's usage limit ran out.** The staff email wasn't run on Carbon or Helium, ran only once with 1.9.0 on Neon, and the three older cases weren't rerun on Gemini at all.
- **Four Carbon runs have only the board update.** Two per version lost their chat reply when the model tried a command the harness denies. They were graded on the document. One of the three Carbon runs with 1.9.0 (`run-0`) is the run from the 1.9.0 test, because its third run hit the usage limit. The Claude runs with 1.9.0 on this case also come from that test.
- **The graders knew what to look for.** The new check says what counts as invented. They didn't know which version wrote what.
- **The staff's share of the gain is still often missing.** Sonnet, Neon and Helium skipped it in most runs with both versions, Haiku with 1.9.0 only.

Every reply and grade is in [`runs/`](runs/), all numbers are in [`benchmark.json`](benchmark.json). [`run_agy.py`](run_agy.py) reruns the Gemini part; it needs the standalone seats of both versions, from the release zips, in `seats/old/` and `seats/new/` next to it.
