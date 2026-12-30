import sys
input = sys.stdin.readline



while True:
    k, *s = map(int, input().split())
    if k == 0:
        break
    
    ls=[]
    ans = []

    def dfs(n, ls):
        if len(ls) == 6:
            ans.append(' '.join(map(str, ls)))
            return
        if 6-len(ls) > k-n:
            return
        
        ls.append(s[n])
        dfs(n+1, ls)

        ls.pop()
        dfs(n+1, ls)

    dfs(0, ls)
    print('\n'.join(ans))
    print()