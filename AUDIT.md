Auditing error rates by channel

The keyword router’s error rate is 27/39 ≈ 0.69 for web and 17/21 ≈ 0.81 for mobile; overall it is 44/60 ≈ 0.73. Mobile has the higher error rate.
Web tickets average 11.3 words (standard deviation 3.0); mobile tickets average 5.0 words (standard deviation 1.8). Web tickets are longer and more variable.
A plausible explanation is that the router relies on explicit keywords found more often in longer, web-style wording. Shorter mobile tickets may trigger its rules less often, raising the error rate.
To test this explanation without changing the router, compare web and mobile error rates among tickets with 5–7 words. A smaller gap would support the effect of ticket length.

Ticket text in this sample did not show obvious IDs or email addresses (0 tickets with 6+ digit runs and 0 tickets with @). However, free‑text fields can still contain other sensitive information such as names or internal system details.

Mitigation (bias): Regularly measure misroute rates for web and mobile tickets, and if the mobile rate stays higher, adjust routing rules or training data until the gap between mobile and web misroutes shrinks.

Mitigation (privacy): Scan ticket text for IDs, emails, or names before sending it to any external AI tool, mask what you find, and regularly sample tickets to confirm that unmasked sensitive text stays at 0.

Transparency

There was a ticket about a user being signed out of everywhere; the rule router sent it to Account, and the learned router sent it to Other.

A rule router uses a keyword rule to send a message to a queue; for example, a message mentioning being signed out is sent to the Account team.

A learned router compares a message with similar past tickets and uses probability to select the best‑match category, which is harder for a customer to read as a simple “because…”.

For a customer to contest a bad route, they need to see which queue it went to, what text the system used, a short reason for the decision, and a way to reach a human to correct it.

The organization running support is accountable for routing errors and outcomes, not “the AI system.”

Work and jobs

Replaced: manually reading every new ticket and choosing the first queue.
Changed: reviewing tickets when the router is unsure or customers appeal, and fixing wrong routes.
Mitigation + measure: agents’ performance reviews are not based only on how many tickets the router auto‑closes; each quarter, 100% of agents should have at least 10 manually reviewed tickets included in their evaluation.