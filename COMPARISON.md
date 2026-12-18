Classifier and rule errors

- T232 – Text: "How do I set a new password if I originally signed up with Google?"
  - True: account; rules: other; classifier: other.
  - Cause: insufficient or misleading examples for account issues involving third‑party login and passwords, and missing rule coverage for this pattern.

- T256 – Text: "paid for pro, still shows free"
  - True: billing; rules: other; classifier: billing.
  - Cause (rules): missing keyword / rule coverage for short billing phrases like "paid for pro" that don’t mention "charge", "bill", or "refund".

- T122 – Text: "Do you have an API so I can connect my notes to other tools?"
  - True: other; rules: other; classifier: account.
  - Cause (classifier): sparse or misleading training examples about API/integrations, so the classifier overgeneralizes to account.

- T156 – Text: "Uploading a photo from my camera roll rotates it sideways."
  - True: technical; rules: other; classifier: account.
  - Cause (rules): miss technical issues described without explicit words like "error", "crash", or "bug".
  - Cause (classifier): weak coverage of media upload/display bugs in training examples, leading to a wrong account prediction.

- T170 – Text: "sign out everywhere how"
  - True: account; rules: other; classifier: account.
  - Cause (rules): missing keyword and shorthand coverage for short, informal account logout requests (no "log out", "sign out of all devices").

Error patterns


Rules:

Often miss requests expressed with unfamiliar, brief, or indirect wording (T256, T156, T170).
Tend to fall back to other when wording doesn’t match known phrases.

They often miss short or indirect wording (like T256 “paid for pro, still shows free” and T170 “sign out everywhere how”), so they fall back to other when the phrasing doesn’t match their exact keywords.

Classifier:

Can misroute less‑represented topics like API/integrations (T122).
Sometimes fails when patterns weren’t well covered in training, such as Google signup + password and media upload bugs (T232, T156).

Across the test set, the rules were wrong 44 times, while the classifier was wrong 19 times.

It mainly fails when training coverage is thin or skewed (like API/integration in T122 or special cases like T232 and T156), so it sometimes defaults to a common category like account

Recommendation


For a task like this, I would deploy the classifier. On the held‑out test set it makes 19 mistakes, compared with 44 for the rule‑based router. It also handles short or informal wording better: for example, it gets billing/account tickets like T256 (“paid for pro, still shows free”) and T170 (“sign out everywhere how”) right, where the rules fall back to other.