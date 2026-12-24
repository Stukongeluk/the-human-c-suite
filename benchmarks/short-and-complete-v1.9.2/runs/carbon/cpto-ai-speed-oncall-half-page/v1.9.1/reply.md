Keep the AI coding tools, and pair that 25% shipping gain with stability gates and immediate relief for your two on-call teams before 2x paging turns into customer outages or attrition. I saved your half-page CEO draft in [ceo-ai-coding-and-oncall.md](ceo-ai-coding-and-oncall.md).

Your CEO wants visible return on the AI investment and faster customer delivery, which makes sense. The trap is letting "+25% shipped" get baked into roadmap promises or headcount plans before subtracting the rework, security risk, and operational load paying for it—a well-documented pattern when AI speeds up code generation while review and testing stay unchanged (DORA 2025; Uplevel saw 41% more bugs with Copilot, and Veracode found security flaws in 45% of AI-coded test tasks).

**What to do next:**
1. **Walk your CEO through this privately first**, before the 25% headline enters a board update or Q1 plan. A line you can use: *"The 25% speed-up is real momentum and I want us to keep it—right now our two on-call teams are absorbing double the pages, so let's spend four weeks pairing AI speed with smaller changes and stability gates before we promise extra capacity."*
2. **Diagnose with the two on-call teams**, not from a dashboard alone. Check how many pages are customer-impacting incidents versus noisy alerts, protect rest and compensation after heavy nights, and co-design change guardrails with tech leads (smaller pull requests, automated test and security checks, and shipping teams helping fix repeat pages). Keep all metrics at team and service level—never rank individuals by commits, AI tool usage, or incidents. *(Not legal advice: have HR or employment counsel check working-time rules and any works-council obligations before changing on-call rotas or enabling AI-usage analytics.)*

**Two checks that could change this answer:**
- Does "25% more" count merged pull requests and tickets, or customer-adopted outcomes—and are the teams shipping faster separate from the two teams carrying the pager?
- Did a traffic jump, major release, or infrastructure migration happen over the same window?

If you want sharper figures before sending the memo, may I read your Git/CI-CD logs, paging and incident history, and customer defect data (read-only)?

I'm assuming the 2x page spike tracks higher change volume rather than a single broken migration, and that no headcount or roadmap commitments rest on the 25% yet. What am I missing, and what would make this wrong?
