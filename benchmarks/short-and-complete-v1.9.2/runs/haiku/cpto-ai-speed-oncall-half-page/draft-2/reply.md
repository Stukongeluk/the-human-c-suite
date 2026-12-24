Keep the AI coding tools, but fix the on-call load before we add more work to those two teams. Here is the memo for the CEO.

---

**Subject: AI coding tools: more output, more pages**

Since we gave developers AI coding tools, they ship 25% more. That is output, not yet value. The two on-call teams are now paged twice as often, so the extra code is costing us reliability. We keep the tools, measure outcomes, and reduce the paging load first.

**What we know:** output per developer is up 25%, and pages for the two on-call teams have doubled.

**What we don't know yet:** whether the new code causes the extra pages (likely, not yet checked), whether the extra output is new features or more fixes, and whether customers see more incidents.

**What we propose:**

1. Measure outcomes for every team using the tools over the next six weeks: change failure rate, customer-facing incidents, and time to restore service.
2. Add review and test gates for AI-written code, starting with the services the two on-call teams own.
3. No new feature commitments for those two teams until their page rate is back to its earlier level.
4. Fix the alerts that wake people most in the next sprint cycle.
5. Protect recovery time after a night of pages.

**Not planned:** cutting engineers. The productivity gain doesn't justify fewer people yet. We will review that when the outcome numbers are in.

**Decision needed:** agree the outcome measures and the on-call plan.

---

Around the memo: the 25% figure is a measure of output, so the memo keeps it apart from value. Before it goes out, confirm the cause of the extra pages with the on-call teams, and confirm how the 25% was counted. What am I missing, and what would make this wrong? If the extra pages come from a different cause, such as a recent infrastructure change, the first two proposals change.
