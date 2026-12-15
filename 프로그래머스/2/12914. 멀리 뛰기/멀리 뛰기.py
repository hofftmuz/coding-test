def solution(n):
    dp = [0]*(n+1)
    
    dp[0]= 1
    for i in range(1, n+1):
        # dp[i]+1 if dp[i-1]+1 < n
        # dp[i]+2 if dp[i-2]+2 < n
        # 문제는 i == n일 경우
        # dp[n+2]는 리스트의 범위를 벗어나기 때문에 매번 체크하는 방식으로 진행?
#         dp[i]+=dp[i-1] if i-1 >= 0  else 0
        
#         dp[i]+=dp[i-2] if i-2 >= 0  else 0
        dp[i] = dp[i] + dp[i-1] + dp[i-2]
    return dp[n] % 1234567