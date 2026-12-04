def solution(s):
    ls = list(map(int, s.split()))  
    answer = []
    
    answer.append(min(ls))
    answer.append(max(ls))
    
    return ' '.join(map(str, answer))