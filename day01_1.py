from collections import defaultdict

with open('inputs/day01.txt') as f:
    lines = f.readlines()

nums = [int(line.strip()) for line in lines]

appearances = defaultdict(int)

for num in nums:
    appearances[num] += 1

top3 = list(map(lambda entry: entry[0], sorted(appearances.items(), key=lambda entry: entry[1], reverse=True)))[:3]

total = 1

for num in top3:
    total *= num

print(total)