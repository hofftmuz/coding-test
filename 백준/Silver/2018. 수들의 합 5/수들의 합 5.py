import sys
input = sys.stdin.readline
n=int(input())
answer,s=0,0
left,right=1,1
while right <= n:
    if s+right == n:
        answer+=1
        s-=left
        left+=1
    elif s+right < n:
        s+=right
        right+=1
    else:
        s-=left
        left+=1
print(answer)
        
