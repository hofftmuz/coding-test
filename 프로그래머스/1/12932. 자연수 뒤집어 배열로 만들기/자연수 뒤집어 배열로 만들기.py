def solution(n):
    n_str = str(n)[::-1]    
    answer = [digit for digit in n_str]
    answer = list(map(int,answer))
    return answer

# 1. 받은 숫자를 문자열로 바꿔서 뒤집음
# 2. 문자열인 숫자를 쪼개서 리스트로 넣고 반환