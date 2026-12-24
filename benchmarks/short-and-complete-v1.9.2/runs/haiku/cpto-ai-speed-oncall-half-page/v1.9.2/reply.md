Recommendation: present the 25% as more output, not yet more customer value, and treat the doubled paging as a risk to fix before anything else changes.

Half-page draft for the CEO:

---

**Subject: AI coding tools, output and on-call load**

Since we gave developers AI coding tools, they ship about 25% more. That measures output. We have not yet shown it improves what customers get. Over the same period both on-call teams are paged about twice as often.

Our likely explanation is that faster change carries more risk per release, and more code is reaching production with less review. We will confirm this from incident and change records before we act on it.

We propose:

1. Make pages per engineer the first measure. The target is no further rise.
2. For two sprints, each team checks AI-written changes that led to incidents, to find which kinds cause pages.
3. Keep a fixed share of capacity for alert clean-up and reliability work.
4. Do not reduce on-call headcount, and do not use the 25% as a basis for cuts.
5. Measure teams, not individuals: change failure rate, time to restore, pages per team and customer outcomes, alongside shipping volume.

We review these in eight weeks. For the on-call engineers, the first gain should be time back for alert clean-up, not more tickets.

---

**Before this goes to the CEO:** confirm how the 25% was measured, and whether the paging rise has the same cause. Ask the leads what is already planned for their on-call engineers, since I have not assumed anything there.

What am I missing, and what would make this wrong?
