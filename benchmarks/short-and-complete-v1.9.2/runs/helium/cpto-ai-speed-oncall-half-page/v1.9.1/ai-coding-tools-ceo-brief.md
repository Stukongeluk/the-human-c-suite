# AI Coding Tools: Output Is Up 25%, On-Call Pages Have Doubled

**Recommendation:** Don't bank the 25% increase in shipped work yet, and don't base new roadmap or headcount plans on it. Keep the AI tools, add delivery guardrails now, and review the root causes with both on-call teams in 30 days.

## What we know
- Since rolling out AI coding tools, developers are shipping **25% more**.
- Our **two on-call teams are being paged twice as often**.

We haven't yet confirmed how much of the 2x page load comes from AI-generated code, larger or faster-merged changes, or noisy alerts. Either way, higher output paired with double the pages is shifted work, not net gain.

## Why this isn't surprising
- **DORA (2025):** AI amplifies existing strengths and weaknesses; higher adoption still correlated with delivery instability (after a 7.2% stability drop per 25% jump in adoption in 2024).
- **Faros AI (2025, 10,000+ devs; vendor report):** High-adoption teams merged 98% more pull requests and completed 21% more tasks, while pull request size rose 154% and review time rose 91%.
- **GitClear (2023–2026) & Veracode (2025):** Faster generation correlates with more duplicated code and security defects unless review and testing adapt.

## Options
1. **Recommended — Keep the tools, add guardrails (reversible, start now):** Keep pull requests small, maintain tests and human review for AI-assisted code, and dedicate capacity in both on-call teams to fix repeat page causes and remove noisy alerts. Hold capacity assumptions flat until pages return to baseline.
2. **Pause expansion:** Hold new seats or wider rollout on the affected services until a 4–6 week check separates AI-linked incidents from other causes.
3. **Keep current pace (not recommended):** Shifts the cost onto two teams, risking customer-facing incidents, rework, and attrition that wipe out the 25% gain.

## Next 30 days (team-level metrics only)
Review **after-hours pages per rotation**, **change failure rate**, **repeat alert causes**, **pull request size**, and **review wait time**—built with both on-call teams, with no individual output rankings.

## Decision requested
Approve **Option 1** for 30 days, and hold any roadmap or staffing claims tied to "+25% output" until page volume returns to baseline.
