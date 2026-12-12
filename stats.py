from tickets import load_tickets
import numpy as np

tickets = load_tickets("train")
word_counts = []
for ticket in tickets:
    text_count = len(ticket["text"].split())
    word_counts.append(text_count)
n = len(word_counts)
mean_word_counts = sum(word_counts) / len(word_counts)
sorted_counts = sorted(word_counts)
if n % 2 == 1:
    median = sorted_counts[n // 2]
else:
    left = n // 2 - 1
    right = n // 2
    median = (sorted_counts[left] + sorted_counts[right]) / 2

np_mean = np.mean(word_counts)
np_median = np.median(word_counts)


print("mean_word_counts:", mean_word_counts)
print("median:", median)
print("np_mean:", np_mean)
print("np_median:", np_median)
