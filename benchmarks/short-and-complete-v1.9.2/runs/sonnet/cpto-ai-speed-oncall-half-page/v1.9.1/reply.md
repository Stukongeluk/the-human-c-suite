**AI tools: faster delivery, less stable service**

**Recommendation:** for the next quarter, spend part of the speed gain on stability, starting with the two on-call teams.

Since we introduced AI coding tools, developers ship about 25% more. The two on-call teams are now paged twice as often. I own both numbers, and we shouldn't report the first without the second.

The likely link is that more and larger changes are reaching production than our review and testing can absorb. I haven't confirmed that. Industry research points the same way: DORA's 2025 report found AI adoption linked to higher throughput but also more instability.

**What I propose**
1. **Within two weeks:** trace the extra pages to their causes (recent changes, noisy alerts, other) and check what "25% more" counts.
2. **For one quarter:** the two teams put about a fifth of their capacity into the top causes, tests and alert clean-up. If their gain is also 25%, they would still ship about what they did before.
3. **For AI-written and other code:** smaller changes, human review and automated tests before release.
4. **For the people:** track out-of-hours pages per person on rotation, and give rest time after bad nights.

**What I need from you:** agreement that some roadmap items may move, and that we don't plan headcount or new commitments around the 25% yet.

**How we'll judge it:** pages per rotation, change failure rate and time to recover, reviewed monthly alongside delivery.
