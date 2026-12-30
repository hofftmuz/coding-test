import sys
input = sys.stdin.readline
from itertools import combinations
l = []

while 1:
    if len(l) != 0 and l[-1][0] == 0:
        break
    tmp = list(map(int, input().split()))
    l.append(tmp)

l.pop()

answer = []
for ls in l:
    s = ls[1:]
    for x in combinations(s, 6):
        answer.append(x)
    answer.append(" ")

answer.pop()

for r in answer:
    print(*r)