# # 연속하는 자연수들의 합으로 n
# def solution(n):
#     ls = [ i for i in range(1, n+1)]
#     count = 0
#     for idx, val in enumerate(ls):
#         j = idx
#         sum = 0 
#         while sum < n:
#             if j < len(ls):
#                 sum += ls[j]
#                 j += 1
#         if sum == n:
#             count+=1
#     return count
def solution(n):
    count = 0
    for start in range(1, n+1):
        total = 0
        num = start 
        while total < n:
            total += num
            num += 1
        if total == n:
            count += 1
    return count 