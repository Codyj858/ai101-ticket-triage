from tickets import load_tickets
from vectors import tokenize, tokenize_all, cosine
import numpy as np

def build_vocab_index(train_tickets):
    tokens_per_ticket = tokenize_all(train_tickets)
    vocab_set = set()
    for tokens in tokens_per_ticket:
        for token in tokens:
            vocab_set.add(token)
    vocab = sorted(vocab_set)
    index = { word: i for i, word in enumerate(vocab) }
    return vocab, index

def vectorize_text(text, index):
    vector = np.zeros(len(index), dtype=int)
    tokens = tokenize(text)
    for token in tokens:
        if token in index:
            idx = index[token]
            vector[idx] += 1
    return vector


def classify_ticket_knn(new_ticket_text, train_tickets, k):
    vocab, index = build_vocab_index(train_tickets)
    new_vec = vectorize_text(new_ticket_text, index)
    all_neighbors = []
    counts = {}
    
    for ticket in train_tickets:
        train_vec = vectorize_text(ticket["text"], index)
        sim = cosine(new_vec, train_vec)
        all_neighbors.append({
            "id": ticket["id"],
            "category": ticket["category"],
            "similarity": sim
        })
    all_neighbors.sort(key=lambda n: n["similarity"], reverse=True)
    top_k = all_neighbors[:k]
    for neighbor in top_k:
        cat = neighbor["category"]
        counts[cat] = counts.get(cat, 0) + 1
    max_votes = max(counts.values())
    winners = [cat for cat, c in counts.items() if c == max_votes]
    nearest_cat = top_k[0]["category"]
    if len(winners) == 1:
        predicted_category = winners[0]
    else:
        if nearest_cat in winners:
            predicted_category = nearest_cat
        else:
            predicted_category = winners[0]

    vote_share = max_votes / k
    neighbors = top_k
    return predicted_category, vote_share, neighbors

if __name__ == "__main__":
    train_tickets = load_tickets("train")
    my_tickets = [
        "My wifi keeps dropping every few minutes",
        "I was charged twice on my credit card",
        "I can't log in to my profile anymore",
    ]
    for text in my_tickets:
        print("\nTEXT:", text)

        pred1, share1, neigh1 = classify_ticket_knn(text, train_tickets, k=1)
        print("k=1", pred1, share1)
        print(" neighbors (k=1):", neigh1)

        pred5, share5, neigh5 = classify_ticket_knn(text, train_tickets, k=5)
        print("k=5", pred5, share5)
        print(" neighbors (k=5):", neigh5)
