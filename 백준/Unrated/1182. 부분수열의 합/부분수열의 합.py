import sys
from collections import deque
input = sys.stdin.readline

n, s = map(int, input().split())
l = list(map(int, input().split()))

q = deque([(0, 0)])
answer = 0

while q:
    idx, cur_sum = q.popleft()
    if idx == n:
        if cur_sum == s:
            answer+=1
        continue
    q.append((idx+1, cur_sum+l[idx]))
    q.append((idx+1, cur_sum))

if s == 0:
    answer-=1
print(answer)