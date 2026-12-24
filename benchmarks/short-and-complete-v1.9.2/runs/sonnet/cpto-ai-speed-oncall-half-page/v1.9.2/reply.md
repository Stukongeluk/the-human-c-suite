I wouldn't report the 25% as a win without the paging beside it. Here is the half page:

---

**AI coding tools: more shipped, twice the pages**

Developers are shipping 25% more. The two on-call teams are being paged twice as often. I don't yet count this as a net gain, and fixing it is my job.

**Likely cause, not yet proven:** more changes, and possibly larger ones, are reaching production faster than review, testing and alerting can absorb. Google's DORA 2025 research also found instability remaining as AI use grew. Within two weeks we will check pages against recent releases, change size, failure rate and noisy alerts.

**Proposed now, for the on-call teams**
- Move engineers from feature work to help fix the causes of the most frequent pages.
- Smaller releases and tighter review and test gates on the affected services.
- Silence or fix alerts that need no action.
- Rest time after disturbed nights, and on-call pay reviewed.

**The gain:** I propose part of it goes to reliability first, and that engineers get a visible share, such as protected learning time.

**What it costs:** some of the 25%, for now.

**Decision I need:** your agreement to trade feature speed for stability until pages are back to the earlier level. I'll report in four weeks: pages per team (including out of hours), failed changes and delivery.

---

**Check before sending**
- What does "25% more" count: pull requests, tickets or features customers use?
- Did the rise in pages start with the tools? A migration, traffic growth, new alerting or a smaller rota could also explain it.
- How are these teams coping, and is anything already in place for them?

May I look at your incident, paging and deployment data, read-only? What am I missing, and what would make this wrong?
