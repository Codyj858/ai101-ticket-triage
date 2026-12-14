from collections import Counter
from tickets import load_tickets
import numpy as np
import math

def load_training_tickets():
    tickets = load_tickets("train")
    return tickets

def tokenize(text):
    lower = text.lower()
    parts = lower.split()
    cleaned_parts = [word.strip(".,!?:;()") for word in parts]
    return cleaned_parts

def tokenize_all(tickets):
    all_tokens = []
    for ticket in tickets:
        text = ticket["text"]
        tokens = tokenize(text)
        all_tokens.append(tokens)
    return all_tokens

def dot(a, b):
    total = 0
    for i in range(len(a)):
        total += a[i] * b[i]
    return total
def norm(a):
    total = 0
    for x in a:
        total += x * x
    return math.sqrt(total)
def distance(a, b):
    total = 0
    for i in range(len(a)):
        diff = a[i] - b[i]
        total += diff * diff
    return math.sqrt(total)

if __name__ == "__main__":
    tickets = load_training_tickets()
    tokens_per_ticket = tokenize_all(tickets)
    print(len(tokens_per_ticket))
    print(tokens_per_ticket[0])

    vocab_set = set()
    for tokens in tokens_per_ticket:
        for token in tokens:
            vocab_set.add(token)
    vocab = sorted(vocab_set)
    print(len(vocab))
    print(vocab[:30])

    index = { word: i for i, word in enumerate(vocab) }
    vector = np.zeros(len(vocab), dtype=int)
    first_tokens = tokens_per_ticket[0]
    for token in first_tokens:
        if token in index:
            idx = index[token]
            vector[idx] += 1
    print("vector length:", len(vector))
    nonzero_words = [(vocab[i], count) for i, count in enumerate(vector) if count > 0]
    print(nonzero_words)
