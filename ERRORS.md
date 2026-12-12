TRAIN MISSES(examples):
    {'id': 'T008', 'text': 'can u add folders inside folders', 'expected': 'other', 'predicted': 'other-default'}
    {'id': 'T009', 'text': 'code from ur email didnt work', 'expected': 'billing', 'predicted': 'other-default'}
    {'id': 'T011', 'text': 'I want to downgrade from Team to Pro. Will I get a prorated credit for the rest of the month?', 'expected': 'billing', 'predicted': 'other-default'}
    {'id': 'T012', 'text': 'When I export a note to PDF, the images are missing from the file.', 'expected': 'technical', 'predicted': 'other-default'}
    {'id': 'T013', 'text': 'love this app!!', 'expected': 'other', 'predicted': 'other-default'}
    {'id': 'T014', 'text': 'how do i archive a notebook', 'expected': 'other', 'predicted': 'other-default'}
    {'id': 'T015', 'text': 'Please add support for LaTeX math in notes.', 'expected': 'other', 'predicted': 'other-default'}
ERRORS:
    T001 – rule conflict / overly broad login rule
    T008 – missing keyword
    T009 – unexpected wording (email code; router doesn’t understand phrasing)
    T011 – missing keyword (billing)
    T012 – missing keyword (technical export)
    T013 – missing keyword (feedback)
    T014 – missing keyword (archive)
    T015 – missing keyword (feature request)
    
REASONING:
    T008: "can u add folders inside folders"
        Expected: other, Predicted: other-default
        Cause: missing keyword / no rule
        Why: No rule recognizes “folders”; everything falls to default.

    T009: "code from ur email didnt work"
        Expected: billing, Predicted: other-default
        Likely about verification / billing/2FA code tied to account/billing. Router didn’t recognize slang “ur”, short “code”, or email context.
        Cause: unexpected wording / weak pattern (your rules probably don’t handle this wording, so it falls to default).

    T011: "downgrade from Team to Pro... prorated credit"
        Expected: billing, Predicted: other-default
        Billing concept is clear: downgrade, prorated credit. Router lacks billing-specific keywords like “downgrade”, “prorated”, “credit”.
        Cause: missing keyword (billing coverage gap).

    T012: "export a note to PDF, images are missing"
        Expected: technical, Predicted: other-default
        Clear technical bug: export feature, images missing. No rule for “export”, “PDF”, “images missing”.
        Cause: missing keyword (technical feature rule missing).

    T013: "love this app!!"
        Expected: other, Predicted: other-default
        Pure feedback, very short, no obvious category keywords.
        Cause: missing keyword / fallback (no rule for “feedback / praise”, so it hits default).
        
    T014: "how do i archive a notebook"
        Expected: other, Predicted: other-default
        Account/content management action. No rule with “archive” or “notebook”.
        Cause: missing keyword (feature not covered).
        
    T015: "Please add support for LaTeX math in notes."
        Expected: other, Predicted: other-default
        Feature request. “LaTeX” is a rare word, likely not in rules at all.
        Cause: missing keyword / feature-request coverage.

| id   | expected  |predicted  |cause                                              | fixable?|
|------|-----------|-----------|---------------------------------------------------|---------|
| T012 | technical | other     | no technical rule; export/PDF/image words unused  | yes     |
| T017 | technical | other     | no technical rule; UI bug words unused            | yes     |
| T018 | account   | other     | very vague text, no clear account keyword         | no      |
| T020 | account   | other     | no account rule for sign-in / code / SMS wording  | yes     |
| T023 | billing   | other     | no billing rule for bank/payment wording          | yes     |
| T026 | billing   | other     | no billing rule for auto‑renew/charge wording     | yes     |
