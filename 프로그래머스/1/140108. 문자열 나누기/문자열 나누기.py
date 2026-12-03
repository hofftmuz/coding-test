def solution(s):
    result = 0
    cntX, cnt2 = 0, 0
    for digit in s:
        if cntX == cnt2:
            result += 1
            k = digit
        if k == digit:
            cntX += 1
        else:
            cnt2 += 1
    return result