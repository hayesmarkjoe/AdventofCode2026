#!/usr/bin/env python

# Calculate the distance using my program (input.txt) against repeating roygbv

def total_distance(program):
    pos = {c: i for i, c in enumerate("roygbv")}
    cur = 0 # start at red
    total = 0
    for ch in program.strip():
        nxt = pos[ch]
        step = (nxt - cur) % 6
        total += step if step else 6 # same color = full lap
        cur = nxt
    return total

print(total_distance(open("input.txt").read()))
