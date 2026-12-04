def solution(s):
    answer = True
    st = []
    for digit in s:
        if digit == '(':
            st.append('(')
        else:
            if len(st) == 0:
                answer = False
                break
            st.pop()
    return len(st) == 0 and answer 