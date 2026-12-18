# def solution(arr):
#     s_val = max(arr)
#     flag = True
#     while flag:
#         for idx, x in enumerate(arr):
#             if s_val % x != 0:
#                 s_val+=1
#                 break
#             if idx == len(arr)-1:
#                 flag=False
#     return s_val

def solution(arr):
    s_val = max(arr)
    while not all(s_val % x == 0 for x in arr): 
        s_val += 1
    return s_val
#all , any
