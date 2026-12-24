# AI Coding Tools: Higher Output, Higher On-Call Load

**Bottom line:** Since rolling out AI coding tools, developers are shipping 25% more, while our two on-call teams are being paged twice as often. That is not yet a net productivity gain—some of the speed in writing code is likely being paid back in production instability and on-call load. We should keep the tools, pause treating the 25% as banked capacity, and tighten our quality and reliability gates over the next four weeks.

**Why this is likely happening**
Industry data shows the same pattern: DORA's 2025 report (nearly 5,000 respondents) found that AI coding tools can raise throughput, yet delivery instability persists unless code review, testing, and deployment safeguards scale alongside them. Faster code generation tends to move the bottleneck downstream—into review, testing, and production operations.

**What we propose next**
1. **Verify the cause (next 2 weeks):** Audit recent pages to separate changes that broke production from noisy alerts or pre-existing debt, and check whether customer-facing incidents rose in parallel.
2. **Protect the two on-call teams now:** Give them dedicated capacity to fix the top repeat page causes, clear noisy alerts, and ensure recovery time after heavy shifts so we do not burn out the people keeping production up.
3. **Match guardrails to the new pace:** Keep human code review, automated test coverage, and smaller pull requests standard for AI-assisted changes, and tie shipping teams directly into blameless post-mortems when their changes trigger pages.

**How we will report progress**
Starting next month, we will track shipping volume alongside change failure rate, out-of-hours pages per rotation, and customer-impacting incidents—so we measure real, sustainable delivery rather than raw output.
