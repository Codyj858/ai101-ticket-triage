from tickets import load_tickets
from classifier import classify_ticket_knn

if __name__ == "__main__":
    train_tickets = load_tickets("train")   # all 240
    test_tickets = load_tickets("test")     # test set

    wrong = 0
    for ticket in test_tickets:
        predicted, _, _ = classify_ticket_knn(ticket["text"], train_tickets, 9)
        if predicted != ticket["category"]:
            wrong += 1

    print("k=9 test error =", wrong, "out of", len(test_tickets))