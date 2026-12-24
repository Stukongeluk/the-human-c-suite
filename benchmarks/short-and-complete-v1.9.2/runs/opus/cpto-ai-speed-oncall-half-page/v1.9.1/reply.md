Tell your CEO the 25% isn't all profit yet, and ask for six weeks in which the two on-call teams spend a fifth of their time on stability. Pages doubled while output rose by a quarter, so you now get about 60% more pages per change shipped (2 ÷ 1.25 = 1.6).

The half page is in [ceo-note.md](ceo-note.md), written without engineering jargon. The six weeks, the fifth and the four steps are my proposals, so agree them with both on-call teams before you send it.

**Check these first, because the CEO may ask:**

- **What does "ship 25% more" count?** If it's pull requests or tickets, say so. That is activity, not customer value.
- **Do the extra pages come from recent changes?** The timing fits, but a noisy new alert, more traffic or one weak system could also explain it. The note calls the cause likely, not proven.
- **How many pages come at night, and how many people share the rota?** With fewer than about six per rota, relief is more urgent than anything else on the page.

The pattern isn't unusual. [Google's DORA research](https://dora.dev/dora-report-2025/) in 2025 linked AI use to higher throughput, but also to less stable delivery.

If you give me read access to your paging and deployment data, I can trace the pages to their causes, by system and never by developer.

What am I missing, and what would make this wrong?
