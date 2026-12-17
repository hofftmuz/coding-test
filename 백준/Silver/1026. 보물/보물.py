import sys
input = sys.stdin.readline

n = int(input())
ls1 = sorted(list(map(int,input().split())))
ls2 = sorted(list(map(int,input().split())), reverse=True)
s = 0
for i in range(n):
    s+=(ls1[i]*ls2[i])
print(s)