# Memo: Keeping Our 25% AI Speed Gain Without Breaking Reliability

**To:** CEO · **From:** Engineering & Product · **Date:** 25 December 2026

Since rolling out AI coding tools, developers ship **25% more**, while our **two on-call teams get paged twice as often (2x)**. Both results sit with me. The speed gain is worth keeping, and we need to stabilize production before treating "+25%" as net new capacity for roadmap commitments or headcount plans.

**Likely cause (and how we will check)**  
Faster code generation typically moves the bottleneck to review, testing, and operations. DORA's 2025 report (~5,000 respondents) shows AI lifts throughput while stability lags without strong delivery guardrails; Faros AI's 2025 study (10,000+ developers; analytics vendor) saw 98% more merged pull requests alongside 154% larger changes. Our likely cause is larger change batches reaching production plus alert noise, which we will check next week against team-level deployment logs, change failure rates, and customer-impacting incidents.

**Options**
1. **Do nothing:** Keep pushing volume. *Risk:* customer-visible outages, security escapes, rework erasing the 25% gain, and burnout or attrition on our two on-call teams.
2. **Pull back AI tools:** Likely slows page growth, while throwing away real engineering speed.
3. **Keep AI tools and add stability gates (Recommended):** Run a four-week, reversible stabilization sprint.

**Proposed 4-week plan**
- **Relieve on-call now:** Silence noisy alerts, protect rest and compensation after heavy nights, and have shipping teams fix repeat pages they trigger.
- **Gate production changes:** Require smaller pull requests, mandatory automated test and security checks, and error-budget pauses on unstable services.
- **Measure net outcomes:** Report team-level customer delivery, change failure rate, after-hours pages, and active AI seat value in four weeks before adjusting capacity plans.
