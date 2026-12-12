from flask import Flask, jsonify
from collections import Counter
from tickets import load_tickets

def words(text):
    lower = text.lower()
    parts = lower.split()
    cleaned_parts = [word.strip(".,!?") for word in parts]
    return set(cleaned_parts)

def route(ticket):
    text = ticket["text"]
    ticket_words = words(text)
    billing_keywords = {"purchase", "$", "charge", "billing"}
    error_keywords = {"can't", "error", "couldn't"}
    login_keywords = {"log", "account", "locked", "login"}
    has_billing = bool(ticket_words & billing_keywords)
    has_error = bool(ticket_words & error_keywords)
    has_login = bool(ticket_words & login_keywords)
    if has_login:
        return "account"
    elif has_billing:
        return "billing"
    else:
        return "other"

counts = Counter()
for ticket in load_tickets("train"):
    category = route(ticket)
    counts[category] +=1
print(counts)
tickets = load_tickets("train")
first = tickets[0]
print(first)


def route_with_trace(text):
    category = "other"
    facts = {}
    trace = []
    ticket_words = words(text)
    has_login = bool(ticket_words & login_keywords)
    has_billing = bool(ticket_words & billing_keywords)

    if has_billing:
        facts["billing_issues"] = True
        trace.append("rule_billing_issue_from_keywords")

    if facts.get("billing_issues") and category == "other":
        category = "billing"
        trace.append("rule_billing_category_from_billing_issue")

    if has_login:
        facts["login_issues"] = True
        trace.append("rule_login_issue_from_keywords")

    if facts.get("login_issues") and category == "other":
        category = "account"
        trace.append("rule_account_from_login_issue")

    return category, trace

if __name__ == "__main__":
    ticket_words = (words("Account locked, can't log in to my billing page!"))
    billing_keywords = {"purchase", "$", "charge", "billing"}
    error_keywords = {"can't", "error", "couldn't"}
    login_keywords = {"log", "account", "locked", "login"}
    has_billing = bool(ticket_words & billing_keywords)
    has_error = bool(ticket_words & error_keywords)
    has_login = bool(ticket_words & login_keywords)
    has_billing_error = has_billing and has_error
    has_billing_no_error = has_billing and not has_error
    has_login_or_billing_error = (has_login or has_billing) and has_error
    print("ticket_words:", ticket_words)
    print("billing_keywords:", billing_keywords)
    print("intersection:", ticket_words & billing_keywords)
    print("error_keywords:", error_keywords)
    print("error_intersection:", ticket_words & error_keywords)
    print("has_billing:", has_billing)
    print("has_error:", has_error)
    print("has_billing_error:", has_billing_error)
    print("has_billing_no_error:", has_billing_no_error)
    print("has_login_or_billing_error:", has_login_or_billing_error)
    print(route_with_trace("I can't log in, my account is locked"))
    print(route_with_trace("You double charged my card for this month's billing"))