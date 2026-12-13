from tickets import load_tickets
import numpy as np
import math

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

def variance(xs):
    mean = sum(xs) / len(xs)
    total = 0
    for x in xs:
        deviation = x - mean
        total += deviation ** 2 
    variance = total / len(xs)
    return variance

def stdev(xs):
    v = variance(xs)
    return math.sqrt(v)

bin_width = 5
bins = {
    "0-4": 0,
    "5-9": 0,
    "10-14": 0,
    "15-19": 0,
    "20-24": 0,
}
min_wc = min(word_counts)
max_wc = max(word_counts)
start = (min_wc // bin_width) * bin_width
print("min_wc:", min_wc, "max_wc:", max_wc)
for wc in word_counts:
    if 0 <= wc <= 4:
        bins["0-4"] += 1
    elif 5 <= wc <= 9:
        bins["5-9"] += 1
    elif 10 <= wc <= 14:
        bins["10-14"] += 1
    elif 15 <= wc <= 19:
        bins["15-19"] += 1
    elif 20 <= wc <= 24:
        bins["20-24"] += 1
for label, count in bins.items():
    print(label + ":", "#" * count)

print("mean_word_counts:", mean_word_counts)
print("median:", median)
print("np_mean:", np_mean)
print("np_median:", np_median)
print(variance([1, 3, 5]))
print(stdev([1, 3, 5]))
print("stdev plain:", stdev([1, 3, 5 ]))
print("stdev numpy:", np.std([1, 3, 5]))
