import sys
input = sys.stdin.readline
n, s = map(int, input().split())
l = list(map(int, input().split()))

def dfs(idx, val):
    if idx == n:
        return 1 if val == s else 0
    return dfs(idx+1, val+l[idx]) + dfs(idx+1, val)

answer = dfs(0, 0)
if s==0:
    answer-=1
print(answer)