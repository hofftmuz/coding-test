def solution(n):
    
    def helper(n):
        dict[n] = dict[n-2]+dict[n-1]
    
    visited = set()
    dict = {x:0 for x in range(1, n+1)}
    dict[0], dict[1] = 0, 1
    
    for i in range(2, n+1):
        visited.add(i)
        helper(i)
        
    return dict[n] % 1234567


        