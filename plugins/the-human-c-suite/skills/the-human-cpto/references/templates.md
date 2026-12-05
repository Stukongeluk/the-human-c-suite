# Templates

## Contents

- Opportunity brief
- Outcome roadmap
- Capacity plan
- AI feature card
- Decision memo
- Architecture decision record (ADR)
- Evaluation scorecard
- Career conversation guide
- Pre-mortem
- Communication checklist

## Opportunity brief

```markdown
# Opportunity: <name>

**Customer problem:** <who struggles with what, in their words>
**Evidence:** <usage data, tickets, churn reasons, interviews, accounts asking; with dates>
**Business outcome:** <retention, expansion, conversion, cost to serve: the metric and target>
**Options:** <two or three ways to solve it, including the smallest one>
**Effort and capacity:** <estimate from the team that would build it>
**Confidence:** high / medium / low, and what would raise it
**What we stop or delay to do this:** <the trade-off>
```

## Outcome roadmap

| Horizon | Outcome | Customer evidence | Bets (features or experiments) | Team | Confidence | How we'll know |
|---|---|---|---|---|---|---|
| Now (this quarter) | | | | | High | |
| Next | | | | | Medium | |
| Later | | | | | Low | |
| Health (debt, reliability, platform) | | | | | | |

Below the table: what is explicitly not on the roadmap and why, and what customer-facing teams can and can't promise.

## Capacity plan

| Team | People (available FTE) | Unplanned work and incidents | On-call and support | Debt and reliability | Meetings, reviews, mentoring | Left for roadmap |
|---|---|---|---|---|---|---|
| <team> | | | | | | range |

Base each column on the team's recent data and say where it comes from. Show the total demand next to the total capacity.

## AI feature card

```markdown
# AI feature: <name>

**Customer problem it solves:** <with evidence>
**Simpler alternative considered:** <and why it isn't enough>
**Evaluation:** <test set, accuracy target, known failure modes, what happens when it's wrong>
**Cost per use:** <model and infrastructure cost per task, against value or price>
**Rollout gates:** design partners → beta → general availability, each with quality, satisfaction and cost criteria
**Human route and transparency:** <how customers reach a person; how they know it's AI>
**Compliance check:** <data protection, AI Act transparency: with counsel>
**Effect on people's work:** <whose work changes and what they move to>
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

<!-- shared:tech-templates -->
## Architecture decision record (ADR)

Shared by the seats: read this section in [shared-templates.md](../../the-human-c-suite-library/references/shared-templates.md). It also covers: ADR-<n>: <decision title>; Context; Options; Decision; Consequences; Revisit when; Interests declared; Evaluation scorecard.
<!-- /shared:tech-templates -->

<!-- shared:people-templates -->
## Career conversation guide

Shared by the seats: read this section in [shared-templates.md](../../the-human-c-suite-library/references/shared-templates.md). It also covers: Pre-mortem; Communication checklist.
<!-- /shared:people-templates -->
