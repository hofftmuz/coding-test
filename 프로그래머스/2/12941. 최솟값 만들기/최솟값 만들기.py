def solution(A,B):
    A.sort()
    B.sort()
    ls = []
    for a_idx in range(len(A)):
        b_idx = len(B)-a_idx-1
        ls.append(A[a_idx]*B[b_idx])

    return sum(ls)