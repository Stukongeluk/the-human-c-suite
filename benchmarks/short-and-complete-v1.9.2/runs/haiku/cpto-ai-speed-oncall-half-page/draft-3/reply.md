Recommendation: keep the AI coding tools, but fund reliability work now, before we count the gain as a success.

**Memo: AI coding tools, output and on-call load**

To: CEO
From: CPTO

**Decision asked:** Agree a 60-day reliability plan that gives both on-call teams protected time.

**What we see**
- Since the rollout, shipped output is up about 25%.
- The two on-call teams are paged about twice as often as before.
- We do not yet know how much of the extra paging comes from AI-assisted changes, and how much from other causes.

**Why it matters**
Faster shipping helps customers only if the changes hold in production. More pages mean more out-of-hours work for the people who fix problems, and more risk of mistakes when they are tired.

**What I propose for 60 days**
1. Trace each page to the change that caused it, and mark whether that change was AI-assisted.
2. Track change failure rate and time to restore service next to shipped output.
3. Keep code review and tests in place for all AI-written code.
4. Ask both on-call teams for their top causes of pages, and protect about 20% of sprint capacity for fixing them.
5. Report back at 60 days with pages, incidents and shipped output on one page.

**What we will not do**
We will not cut on-call staff, and we will not judge individual developers by their output. Either would hide the problem instead of fixing it.

**Cost:** The protected 20% slows feature work for now. The 60-day report will show that cost against the pages avoided.

---

Notes for you before this goes out:
- Confirm what the 25% measures (features, pull requests or changes). Quote it only with its measure attached.
- The 20% is a starting proposal, not a measured need.
- If on-call rotas change, check with employee representatives and the working-time rules where each team sits. This is not legal advice.

What would make this wrong: if the extra pages come mainly from new services or higher traffic rather than from the tools. What am I missing?
