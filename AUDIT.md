Auditing error rates by channel

The keyword router’s error rate is 27/39 ≈ 0.69 for web and 17/21 ≈ 0.81 for mobile; overall it is 44/60 ≈ 0.73. Mobile has the higher error rate.
Web tickets average 11.3 words (standard deviation 3.0); mobile tickets average 5.0 words (standard deviation 1.8). Web tickets are longer and more variable.
A plausible explanation is that the router relies on explicit keywords found more often in longer, web-style wording. Shorter mobile tickets may trigger its rules less often, raising the error rate.
To test this explanation without changing the router, compare web and mobile error rates among tickets with 5–7 words. A smaller gap would support the effect of ticket length.

Ticket text in this sample did not show obvious IDs or email addresses (0 tickets with 6+ digit runs and 0 tickets with @). However, free‑text fields can still contain other sensitive information such as names or internal system details.

Mitigation (bias): Regularly measure misroute rates for web and mobile tickets, and if the mobile rate stays higher, adjust routing rules or training data until the gap between mobile and web misroutes shrinks.

Mitigation (privacy): Scan ticket text for IDs, emails, or names before sending it to any external AI tool, mask what you find, and regularly sample tickets to confirm that unmasked sensitive text stays at 0.