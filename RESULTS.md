TEST RESULTS:
    {'id': 'T008', 'text': 'can u add folders inside folders', 'expected': 'other', 'predicted': 'other-default'}
    {'id': 'T009', 'text': 'code from ur email didnt work', 'expected': 'billing', 'predicted': 'other-default'}
    {'id': 'T011', 'text': 'I want to downgrade from Team to Pro. Will I get a prorated credit for the rest of the month?', 'expected': 'billing', 'predicted': 'other-default'}
    {'id': 'T012', 'text': 'When I export a note to PDF, the images are missing from the file.', 'expected': 'technical', 'predicted': 'other-default'}
    {'id': 'T013', 'text': 'love this app!!', 'expected': 'other', 'predicted': 'other-default'}
    {'id': 'T014', 'text': 'how do i archive a notebook', 'expected': 'other', 'predicted': 'other-default'}
    {'id': 'T015', 'text': 'Please add support for LaTeX math in notes.', 'expected': 'other', 'predicted': 'other-default'}

Router accuracy on train (build) tickets: 0.05
Router accuracy on test (held-out) tickets: 0.0833333333
Most-common-category baseline on test tickets: 0.0

Notes: 
    Router rules were frozen before evalutating on test tickets; no rules were changd after seeing test results.

MAZE RESULTS:
    bfs | maze | path length 22 | explored 53 | max frontier 3
    dfs | maze | path length 22 | explored 22 | max frontier 3
    