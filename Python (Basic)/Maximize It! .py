# Maximize It! 
from itertools import product

k, m = map(int, input().split())

lists = []
for _ in range(k):
    row = list(map(int, input().split()))
    lists.append(row[1:])

maximum = 0

for values in product(*lists):
    value = sum(x*x for x in values) % m
    if value > maximum:
        maximum = value

print(maximum)
