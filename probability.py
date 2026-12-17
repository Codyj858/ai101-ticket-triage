from tickets import load_tickets
from vectors import tokenize, tokenize_all, cosine
import numpy as np

def prior_probability(count_in_category, total_count):
    
    return count_in_category / total_count

def prior_from_tickets(category, tickets):
    count_in_category = sum(1 for t in tickets if t["category"] == category)
    total_count = len(tickets)
    return count_in_category / total_count

def smoothed_p_word_given_category(word, category, tickets):
    category_tickets = []
    for ticket in tickets:
        if ticket["category"] == category:
            category_tickets.append(ticket)
    n_cat = len(category_tickets)

    count_with_word = 0
    for ticket in category_tickets:
        tokens = tokenize(ticket["text"])
        if word in tokens:
            count_with_word +=1
            
    return (count_with_word + 1) / (n_cat + 2)

def bayes_scores(text, tickets):
    tokens = tokenize(text)
    words = set(tokens)
    categories = set()
    for ticket in tickets:
        categories.add(ticket["category"])
    scores = {}
    for category in categories:
        score = prior_from_tickets(category, tickets)
        for word in words:
            score *= smoothed_p_word_given_category(word, category, tickets)
        scores[category] = score
    return scores

def bayes_classify(text, tickets):
    scores = bayes_scores(text, tickets)
    total = sum(scores.values())
    if total > 0:
        conf = {}
        for cat, score in scores.items():
            conf[cat] = score / total
        best_cat = max(conf, key=conf.get)
    else:
        conf = {}
        best_cat = None
    return best_cat, conf
