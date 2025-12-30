#  Iterables and Iterators 
from itertools import combinations

n = int(input().strip())
letters = input().split()
k = int(input().strip())

total = 0
count = 0

for comb in combinations(range(n), k):
    total += 1
    for i in comb:
        if letters[i] == 'a':
            count += 1
            break

probability = count / total
print(f"{probability:.3f}")
