# Templates

## Contents

- Architecture decision record (ADR)
- Evaluation scorecard
- Migration plan
- AI tool pilot plan
- Decision memo
- Career conversation guide
- Pre-mortem
- Communication checklist

<!-- shared:tech-templates -->
## Architecture decision record (ADR)

Shared by the seats: read this section in [shared-templates.md](../../the-human-c-suite-library/references/shared-templates.md). It also covers: ADR-<n>: <decision title>; Context; Options; Decision; Consequences; Revisit when; Interests declared; Evaluation scorecard.
<!-- /shared:tech-templates -->

## Migration plan

| Wave | Teams or services | Why this order | Dates | Support (pairing, training, platform help) | Exit criteria | Owner |
|---|---|---|---|---|---|---|
| Pilot | <one willing team, low-risk service> | | | | | |
| Wave 1 | | | | | | |
| Wave 2 | | | | | | |
| Retire old platform | | | | | | |

Also state: capacity reserved for the migration (not "on top of the roadmap"), how long the old platform stays supported, the rollback plan, and the people indicators watched (on-call load, unplanned work, engagement of the teams doing the work).

## AI tool pilot plan

```markdown
# Pilot: <tool> for <use case>

**Question:** <What would make us scale, change or stop?>
**Teams:** pilot <team(s)> · comparison <team(s)> · **Duration:** 8–12 weeks

## Baseline (before)
Change lead time, cycle time per stage, review wait time, change fail rate, rework,
escaped defects, security findings, developer experience score.

## Ways of working
Small pull requests, tests required, review rules for AI-written code, security scanning, training time.

## Measure (after)
The same metrics for pilot and comparison groups. Self-reported speed-ups noted separately.

## Cost
Seats and API spend, including review and correction time.

## Decision rule (agreed up front)
Scale if <metric> improves by <x> without <quality metric> getting worse; otherwise change or stop.

## Where freed capacity goes
<Debt, reliability, roadmap, mentoring, growth: decided before results are known.>
```

## Decision memo

```markdown
# Decision: <title>

**Decision needed by:** <date> · **Decision owner:** <role> · **Prepared:** <date>

## The problem in one sentence
## What the data says (fact · value · source and date · confidence)
## Options considered (including "do nothing")
## Recommendation
## Human impact (who is affected, how, what we do for them)
## Transition plan
## Communication plan (see the communication checklist)
## Assumptions, and what would change my mind
## Questions for you (pushback welcome)
```

<!-- shared:people-templates -->
## Career conversation guide

Shared by the seats: read this section in [shared-templates.md](../../the-human-c-suite-library/references/shared-templates.md). It also covers: Pre-mortem; Communication checklist.
<!-- /shared:people-templates -->
