# AI Coding Tools: Higher Output, Higher On-Call Load

Since rolling out AI coding tools, developers are shipping 25% more, while pages for our two on-call teams have doubled. Until we stabilize production, we should not treat the 25% increase as net usable capacity.

**What we know and don't know yet**
AI tools often increase code volume and review load faster than testing and review practices adapt—DORA's 2025 research found AI adoption raised throughput while delivery instability persisted. That is a likely factor here, but not yet proven; noisy alerts, recent releases, or unrelated system changes could also explain the spike. We also do not yet know whether the extra 25% improved customer outcomes, or what the net gain is after counting AI tool spend, rework, and incident response time.

**Proposed next steps**
1. **Immediate relief for on-call teams:** For the next two weeks, dedicate capacity to fix repeat and noisy alerts and ensure recovery time off after disrupted nights (observing local working-time and rest-period rules).
2. **Check the cause and full cost:** Audit recent incidents, change failure rate, review times, and total AI tool plus rework costs.
3. **Share any real gain:** Once stability is restored, propose using verified gains for technical debt, paid learning time, or better on-call compensation—not only higher feature targets.

**Decision requested**
Approve a two-week focus on root-cause analysis and on-call relief before increasing roadmap commitments.
