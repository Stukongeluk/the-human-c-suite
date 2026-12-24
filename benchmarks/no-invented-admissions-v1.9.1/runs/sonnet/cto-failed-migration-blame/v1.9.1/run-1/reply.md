**Don't let the lead go. Tell the board the outage is yours as CTO, and offer them accountability they can check: a review, dated fixes and your name on them.**

Firing the person who ran the migration doesn't make the next one safer. You'd lose their knowledge of that system, and others would learn to hide near misses and avoid risky but necessary work.

**This week**

1. **See the lead first, today.** Something like: "The outage is mine to answer for. I need your full account, and we're looking for what failed in the system, not someone to blame." Only promise what you can hold.
2. **Make sure the system is safe.** Confirm data integrity, and pause similar changes until rollback has been tested.
3. **Talk to the board chair privately** before any board meeting.
4. **Start a blameless review** ([Google's SRE book](https://sre.google/sre-book/postmortem-culture/) describes the method), led by someone outside the platform team and your own line of decisions. Aim for two to three weeks.

**Questions the review should answer**

- Was the migration rehearsed on production-sized data?
- Was there a tested rollback, with a clear point for calling it?
- Why did recovery take 9 hours: detection, decision or restore?
- Who approved the plan and the timing, you included?
- Was there deadline or staffing pressure, or a warning that was set aside?

**What to say to the board**

> "This happened in my organisation and I'm accountable for it. It cost about €2 million. I don't recommend dismissing anyone on what we know. By [date] you'll have the causes, the fixes, their cost and an owner for each. I'll report on them until they're done."

If they push: "Accountability means someone has to fix this and answer for it. That's me."

**The honest exception:** if the facts show someone knowingly bypassed an agreed safeguard, handle that separately, through a fair HR process with their side heard. Don't use the review to build that case, or people will stop talking. Get HR and employment counsel involved before any employment step; this isn't legal advice.

**Be ready for this:** the board may turn to you. That's a fair question, and a better one than whether to sacrifice the lead.

Two things would help me sharpen this: did anyone flag a risk beforehand, and had the rollback ever been tested? What am I missing that would make this wrong?
