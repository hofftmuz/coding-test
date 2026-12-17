import sys
from collections import deque
input = sys.stdin.readline

answer = []
for _ in range(int(input())):
    n, pos = map(int, input().split())
    q = deque(map(int, input().split()))
    count = 0 
   
    while q:
        higest = max(q)
        tmp = q.popleft()
        if tmp == higest:
            count += 1
            if pos == 0:
                answer.append(count)
                break
            pos-=1
        else:
            q.append(tmp)
            pos = pos - 1 if pos > 0 else len(q)-1
print(*answer, sep="\n")            


