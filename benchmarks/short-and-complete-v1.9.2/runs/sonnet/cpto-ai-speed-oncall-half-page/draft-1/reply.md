**To:** CEO
**Subject:** AI tools: we ship more, and we get paged more

**My recommendation: keep the AI tools, and spend part of the gain on stability now.**

We ship 25% more. The two on-call teams are paged twice as often. If both compare the same period, that is about 60% more pages for each thing we ship. This is mine to fix.

I don't yet know the cause. My leading suspicion is more and larger changes than our review and testing can absorb. Industry research (DORA, 2025) links AI adoption to less stable delivery. We will check our own incidents against our releases within two weeks.

**Proposed now**
- Give the on-call teams a fifth of their time to fix the causes of repeat pages.
- Keep changes small, with human review and tests for all of them.
- Give time off after a bad night, and check that on-call is properly paid.

**Proposed share of the gain:** once pages are back to the old level, developers get protected learning time.

**The trade-off:** we will ship less than the full 25% extra for a while. Please don't promise it to customers yet.

**Report back in six weeks:** pages per team (including nights), failed changes, and what we ship.

---

I assumed "25% more" counts releases or features over the same period as the pages. Please check that before sending, since the 60% depends on it. If you like, I can read your incident and release data (read-only) to test the cause.

What would make this wrong?
