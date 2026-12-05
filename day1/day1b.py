#!/usr/bin/env python

#find the three least common Ids in the from input and multiply them

from collections import Counter


with open("input-day1.txt") as f:
    ids = [int(line) for line in f.read().split()]

bottom_three = Counter(ids).most_common()[-3:]

answer = bottom_three[0][0] * bottom_three[1][0] * bottom_three[2][0]
print(answer)
