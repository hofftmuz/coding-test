import sys
input = sys.stdin.readline
from itertools import combinations

n = int(input())
l = []
for _ in range(n):
    x, y = map(int, input().split())
    l.append((x, y))

m = float('inf')
for i in range(1, n+1):
    # combinations(뽑을 리스트, 개수)
    for x in combinations(l, i):
        sb = x[0]
        for a, b in x[1:]:
            sb = (sb[0]*a, sb[1]+b)
        sb = sb[0] - sb[1]
        m = min(m, abs(sb))

print(m)