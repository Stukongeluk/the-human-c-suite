Don't report the 25% increase in shipping as a net win while the two on-call teams are being paged twice as often—recommend keeping the AI tools, pausing any capacity claims from the 25%, and spending the next four weeks verifying the cause and protecting on-call. The trap here is mistaking faster code generation for faster delivery when the real cost is shifting downstream onto the two teams keeping production up.

I've saved a half-page draft for your CEO in [ceo-note-ai-coding-and-on-call.md](ceo-note-ai-coding-and-on-call.md). It sticks strictly to what you shared, frames the link as likely until verified, and proposes concrete next steps rather than blaming the tools or the engineers.

**What can start this week (reversible):**
- **Give the two on-call teams immediate breathing room:** protect time to fix the top repeat page causes, silence noisy alerts, and ensure recovery time after heavy shifts.
- **Check the data before changing tools or roadmap plans:** tag the last 30 days of pages by cause (recent deploys vs. noisy alerts vs. existing debt) and check whether customer-facing incidents rose too.
- **Close the feedback loop:** bring the teams shipping changes into blameless post-mortems with on-call, and keep human review, tests, and small pull requests non-negotiable for AI-assisted code.

**What should wait for data:**
- Banking the 25% into roadmap commitments, headcount decisions, or AI spend expansion.
- Pulling the AI tools before you know whether the extra pages come from defective changes, larger pull requests, or unmaintained alerts.

**Three things to confirm before you send the note:**
1. What "25% more" measures (pull requests, deployments, or completed customer work).
2. Whether the two on-call teams are separate from the developers shipping the 25% more.
3. Whether customer-facing incidents or support tickets rose alongside the pages.

If you'd like me to sharpen the note with exact numbers, let me know if I may read (read-only) your paging/incident logs, CI/CD metrics, and PR review data.

**Key assumptions:** The 2x page rise happened after the AI tool rollout and represents real on-call load, and you want to fix the delivery system rather than turn this into an individual-performance exercise.

What am I missing, and what would make this wrong?
