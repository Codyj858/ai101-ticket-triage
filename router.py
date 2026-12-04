def words(text):
    lower = text.lower()
    parts = lower.split()
    cleaned_parts = [word.strip(".,!?") for word in parts]
    return set(cleaned_parts)

if __name__ == "__main__":
    ticket_words = (words("Account locked, can't log in to my billing page!"))
    billing_keywords = {"purchase", "$", "charge"}

    print("ticket_words:", ticket_words)
    print("billing_keywords:", billing_keywords)
    print("intersection:", ticket_words & billing_keywords)