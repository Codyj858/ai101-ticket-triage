from tickets import load_tickets
from classifier import classify_ticket_knn
from router import route

train_tickets = load_tickets("train")
test_tickets = load_tickets("test")
both_right = 0
both_wrong = 0
only_rules_wrong = 0
only_clf_wrong = 0
for ticket in test_tickets:
    ticket_id = ticket["id"]
    true_category = ticket["category"]
    text = ticket["text"]
    ticket = {
        "id": ticket_id,
        "text": text,
        "category": true_category
    }
    rule_pred = route(ticket)
    clf_pred, _, _ = classify_ticket_knn(text, train_tickets, 9)
    print("id:", ticket_id, "true_category:", true_category, "rule_pred:", rule_pred, "clf_pred:", clf_pred)

    if rule_pred == true_category and clf_pred == true_category:
        both_right += 1
    elif rule_pred != true_category and clf_pred != true_category:
        both_wrong += 1
    elif rule_pred != true_category and clf_pred == true_category:
        only_rules_wrong +=1
    elif rule_pred == true_category and clf_pred != true_category:
        only_clf_wrong += 1
wrong_rules = only_rules_wrong + both_wrong
wrong_classifier = only_clf_wrong + both_wrong
    
    
print("both_right:", both_right, "both_wrong:", both_wrong)
print("only_rules_wrong:", only_rules_wrong, "only_clf_wrong:", only_clf_wrong)
print("wrong_rules:", wrong_rules, "wrong_classifier:", wrong_classifier)