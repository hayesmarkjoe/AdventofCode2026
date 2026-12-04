#!/usr/bin/env python

#find the three most common Ids in the from input and multiply them
from collections import Counter


with open("input-day1.txt") as f:
    ids = [int(line) for line in f.read().split()]

top_three = [num for num, count in Counter(ids).most_common(3)]
print(top_three)

answer = top_three[0] * top_three[1] * top_three[2]
print(answer)
