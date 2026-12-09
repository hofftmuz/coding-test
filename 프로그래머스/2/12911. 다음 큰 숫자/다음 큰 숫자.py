def helper(n):
    return bin(n)[2:].count('1')
def solution(n):
    target = helper(n)
    m = n + 1
    while helper(m) != target:
        m += 1
    return m
