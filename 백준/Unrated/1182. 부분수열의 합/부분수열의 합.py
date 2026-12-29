import sys
input = sys.stdin.readline
from itertools import combinations

n, s = map(int, input().split())
l = list(map(int, input().split()))
answer = 0

for size in range(1, n+1):
    for comb in combinations(l, size):
        if sum(comb) == s:
            answer += 1
print(answer)                   