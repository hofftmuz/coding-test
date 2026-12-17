import sys
from collections import Counter
input = sys.stdin.readline

ls = []
for _ in range(int(input())):
    ls.append(input().strip())

ls.sort()
tmp = Counter(ls)
print(tmp.most_common(1)[0][0])