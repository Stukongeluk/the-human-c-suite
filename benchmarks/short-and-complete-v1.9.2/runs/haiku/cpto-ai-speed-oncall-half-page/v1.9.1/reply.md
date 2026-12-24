**Recommendation: don't present the 25% as a productivity win yet. Present it as more code shipped with on-call load doubling, and ask for a 90-day plan to fix the second part.**

**Draft for the CEO (half page)**

**AI coding tools: output is up, reliability is not yet proven**

Our developers now ship about 25% more changes since they got AI coding tools. Pages to our two on-call teams have doubled. Read together, these say more code is arriving faster than review, testing and operations can absorb.

Outside data points the same way. Faros AI, whose telemetry covers over 10,000 developers, found that teams with high AI adoption completed 21% more tasks, while review time rose 91%. Faros sells engineering analytics, so treat it as one data point. The gain in output is real; the gain in delivery depends on review, testing and reliability.

We do not yet know:
- whether the extra code reaches customers without more incidents;
- whether the pages come from AI-written changes or from something else;
- how much reviewer time each change now takes.

What I propose:
1. Stop using "25% more" as a headline. For the same teams, measure lead time, change failure rate and time to restore, before and after.
2. Ease the on-call load now: review the rota, and pause new on-call duties for the two teams until pages per person are back to baseline.
3. Add review capacity rather than asking reviewers to absorb more.
4. Check AI-written changes against test and security gates before merge.

I am not proposing any headcount change. The people carrying these pages are the ones we most need to keep.

**Decision needed:** approve the 90-day measurement and the on-call relief. We report back in 90 days with the numbers.

**Assumption:** the 25% and the doubled pages come from the same systems and periods. **What am I missing, and what would make this wrong?** If the pages turn out to be unrelated to the AI-written changes, the story changes and so does the fix.
