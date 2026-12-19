The keyword rules router and the learned classifier router are used to auto-route customer support tickets (web and mobile) to the right queue/category. This is a narrow AI function, because it only routes support tickets, not any other task, and also fails on short/abbreviated mobile text or when there are no similar tickets. A rule router uses a keyword rule to send a message to a queue; for example, a message mentioning being signed out is sent to the Account team. A learned router compares a message with similar past tickets and uses probability to select the best‑match category, which is harder for a customer to read as a simple “because…”.  Often routes web tickets about account correctly because they have telling keywords in the tickets to fit them in the category, and routes into billing correctly because the tickets close by are usually comparable. However, if there are no tickets close by that have the same category, it can be misjudged into the wrong one, and sometimes misroutes mobile tickets about login when wording is short or abbreviated.

Errors and causes

Keyword web errors: 27 errors out of 39 web tickets
Keyword mobile errors: 17 errors out of 21 mobile tickets
Web tickets ~11.3 words, mobile ~5 words
Rules match long, explicit wording better → mobile has higher error rate.
Learned-router errors weren’t fully measured in my audit, so I can’t report exact counts.

Privacy risk

Risk: free-text tickets can contain sensitive info.
Evidence: my sample had 0 IDs/emails but they can still appear; free-text is inherently risky.
Mitigation: scan and mask IDs/emails/names before sending tickets to external tools.
Check: regularly sample tickets; goal = unmasked sensitive info stays at 0.

Transparency risk

Risk: customers/agents can’t easily see why a route was chosen, especially for the learned router.
Evidence: “signed out everywhere” ticket going to different queues in the two routers; learned model’s decision is hard to read as a simple “because…”.
Mitigation: always store and show the chosen queue, the text used, a short reason, and an appeal path to a human.
Check: measure % of routed tickets that show a reason and appeal option; target ≈ 100%.
For a customer to contest a bad route, they need to see which queue it went to, what text the system used, a short reason for the decision, and a way to reach a human to correct it. The organization running support is accountable for routing errors and outcomes, not “the AI system.”

Effects-on-work risk

Risk: agents judged mainly on auto-closed volume instead of careful review quality.
Evidence: routing replaces manual sorting and changes agents’ role to reviewing/appeals.
Mitigation: ensure performance reviews include manually reviewed tickets, not just auto-closures.
Check: each quarter, 100% of agents should have ≥10 manually reviewed tickets included.

Recommendation

Router can be used, but with monitoring with accuracy, or treated as a draft tool, because high mobile error rate, privacy risk from free text, and the need for transparency and fair job evaluation.