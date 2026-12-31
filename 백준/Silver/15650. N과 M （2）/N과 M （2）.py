import sys
input = sys.stdin.readline
n, m = map(int, input().split())
l = [i for i in range(1, n+1)]
ls = []
def dfs(idx, ls):
    if idx == n and len(ls) == m:
        print(' '.join(map(str, ls)))
        return
    if idx == n and len(ls) != m:
        return
    ls.append(l[idx])
    dfs(idx+1, ls)
    ls.pop()
    dfs(idx+1, ls)

dfs(0, ls)