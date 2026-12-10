from tickets import load_tickets
from flask import Flask, jsonify
from collections import Counter
from router import route


def accuracy(predict, tickets):
    correct = 0
    for ticket in tickets:
        predicted = predict(ticket)
        expected = ticket["category"]
        if predicted == expected:
            correct +=1
    return correct / len(tickets)

def predict_most_common(ticket):
    return "other-default"

def misses(predict, tickets):
    miss_list = []
    for ticket in tickets:
        predicted = predict(ticket)
        expected = ticket["category"]
        if predicted != expected:
            miss = {
                "id": ticket["id"],
                "text": ticket["text"],
                "expected": expected,
                "predicted": predicted,
            }
            miss_list.append(miss)
    return miss_list

heldout_tickets = load_tickets("test")
train_tickets = load_tickets("train")
train_misses = misses(route, train_tickets)

print(accuracy(route, train_tickets))
print(accuracy(route, heldout_tickets))
print(accuracy(predict_most_common, heldout_tickets))
print(len(train_misses))
print(train_misses[4])
print(train_misses[5])
print(train_misses[6])
print(train_misses[7])
print(train_misses[8])
print(train_misses[9])
print(train_misses[10])

