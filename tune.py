import random
from tickets import load_tickets
from classifier import classify_ticket_knn
from probability import bayes_classify

def split_training(tickets):
    """Return (fit, tuning): the first 180 and the last 60 of a seeded shuffle."""
    shuffled = list(tickets)
    random.Random(101).shuffle(shuffled)
    return shuffled[:180], shuffled[180:]
def error_on_tuning_knn(fit_tickets, tuning_tickets, k):
    wrong = 0
    for ticket in tuning_tickets:
        predicted, _, _ = classify_ticket_knn(ticket["text"], fit_tickets, k)
        if predicted != ticket["category"]:
            wrong += 1
    return wrong
def error_on_tuning_bayes(fit_tickets, tuning_tickets):
    wrong = 0
    for ticket in tuning_tickets:
        predicted, _ = bayes_classify(ticket["text"], fit_tickets)
        if predicted != ticket["category"]:
            wrong += 1
    return wrong

if __name__ == "__main__":
    train = load_tickets("train")
    fit_tickets, tuning_tickets = split_training(train)

    for k in [1, 3, 5, 9]:
        err = error_on_tuning_knn(fit_tickets, tuning_tickets, k)
        print("k =", k, "tuning error =", err)
    bayes_err = error_on_tuning_bayes(fit_tickets, tuning_tickets)
    print("Bayes tuning error =", bayes_err)