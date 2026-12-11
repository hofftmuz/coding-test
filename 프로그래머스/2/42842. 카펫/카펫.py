def solution(brown, yellow):
    # 갈색과 노란색의 합한 개수가 두수의 곱이랑 같은 수를 찾고
    # 행의 개수가 3보다 같거나 큰 수 중에서
    # 행 * 2 + 열 * 2 - 4 = 갈색의 개수가 되는 수를 찾아야함.
    
    
        # for i in range(3, tmp//2 + 1):
    #     for j in range(tmp,tmp//2,-1):
    #         # if i*j == tmp:
    #         #     t.add((i,j))
    #         #     print(i,j)
    #         print(i, j)
    
    answer = []
    n = brown + yellow
    ls = []
    # 행이 3부터 시작 -> 3부터 절반 수까지 돌고, 반대의 끝 수부터 돌 때 
    for i in range(3, n+1):
        j = n / i
        if i * j == n and i <= j:
            ls.append((i,j))
        # for j in range(n,1,-1):
        #     if i*j == n :
        #         if i <= j:
        #             ls.append((i,j))

    for x,y in ls:
        print(x,y)
        if x * 2 + y * 2 - 4 == brown:
            answer.append(y)
            answer.append(x)
    
    return answer