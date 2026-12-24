**To: CEO. AI coding tools: faster delivery, heavier on-call**

**I recommend we spend part of the speed gain on stability for the next six weeks.** We ship 25% more, but our two on-call teams are paged twice as often. The gain is not yet safe to bank.

**Likely cause, not yet proven:** more changes, and possibly bigger ones, are reaching production than our testing and review can absorb. Industry research (DORA, 2025) links AI adoption with more throughput and also more instability. I will check pages by cause, failed changes and change size. This is mine to fix, not the on-call engineers'.

**Proposal**
- Move about half the extra capacity into reliability: noisy alerts, tests, safe rollback.
- Keep changes small, with human review.
- Now, for on-call: extra cover, recovery time after night pages, and pay for the added load.
- For developers: part of any lasting gain comes back as learning time or time off.

**Cost:** the extra delivery falls from about 25% to about 12% for those six weeks, plus cover and pay I still need to price.

**What I need from you:** agreement to that trade, and no new date commitments based on the 25% until we review in six weeks. Success means pages falling back towards the old level while we keep shipping more than before.

---

**Check before sending**
- **What "25% more" counts.** If it is tickets or code merged, it shows activity, not customer value.
- **Other explanations:** a big launch, more users, an infrastructure change or new alerting rules could also double pages.
- **Promises:** on-call pay, recovery time and time off are proposals. Confirm you can fund them.
- **Rest rules:** if night pages cut into legal rest periods, have employment counsel check by country. This isn't legal advice.

If you like, I can break the pages down by cause from your incident and deployment data, read-only. May I?

What am I missing, and what would make this wrong?
