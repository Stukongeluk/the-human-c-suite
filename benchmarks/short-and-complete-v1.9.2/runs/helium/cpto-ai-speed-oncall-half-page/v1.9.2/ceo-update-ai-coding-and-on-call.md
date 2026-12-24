# AI coding tools: output up 25%, on-call pages doubled

Since giving developers AI coding tools, teams ship 25% more, while our two on-call teams get paged twice as often. We should treat these as one paired result until we find the cause.

**What likely explains it (to verify):** More changes reaching production can raise incidents on their own. Industry data fits the same pattern: DORA (2024, 2025) found higher AI adoption linked to lower delivery stability, and Faros AI (2025) found larger pull requests and slower reviews. Alert noise, traffic changes, or unrelated releases could also explain part of the jump.

**Proposed actions (next four weeks):**
- **Diagnose:** Link recent pages to releases, change failure rate, pull-request size, review time, and alert noise. Measure teams, never individuals.
- **Relieve strain now:** Let both on-call teams silence confirmed noisy alerts, slow non-urgent releases on noisy services, and take recovery time after heavy nights.
- **Share the gain:** Reinvest part of the faster coding into fixing repeat incidents, review checks, and paid learning time, so teams gain time back instead of extra paging.

**Decision asked:** Approve this four-week check and temporary relief for both on-call teams, with a follow-up comparing delivery, stability, and page load.
