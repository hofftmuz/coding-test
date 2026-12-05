# def solution(s):
#     ls = list(s.split())
#     print(ls)
#     answer =[]
#     for s in ls:
#         print(s)
#         tmp = s.capitalize()
#         answer.append(s.capitalize())
#         print(tmp)
#     #print(ls)
#     #print(ls[0].capitalize())
    
#     return ' '.join(answer)

def solution(s):
    c = 0
    ls = []
    for idx, digit in enumerate(s):
        print(f'{idx}: {digit}')
        if digit == ' ':
            ls.append(s[c:idx+1])
            #현재 다음 인덱스가 다시 시작 문자열 인덱스로
            c = idx+1
        if idx == len(s)-1:
            ls.append(s[c:])
    print(''.join(l.capitalize() for l in ls))
    return ''.join(l.capitalize() for l in ls)
    #print(' '.join( l.capitalize() for l in ls))