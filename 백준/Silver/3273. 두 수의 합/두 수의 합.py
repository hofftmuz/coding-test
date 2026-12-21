import sys
input = sys.stdin.readline

n = int(input())
l = sorted(list(map(int, input().split())))
x = int(input())

i, j = 0, len(l)-1
answer = 0
while i < j:
    if l[i]+l[j] == x:
        answer+=1
        i+=1
        j-=1
    elif l[i]+l[j] < x:
        i+=1
    else:
        j-=1
print(answer)