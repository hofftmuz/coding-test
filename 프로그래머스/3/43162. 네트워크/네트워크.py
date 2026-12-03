def init(n, computers):
    graph = [[] for _ in range(n)]
    for idx, nodes in enumerate(computers):
        temp = [idx2 for idx2, node in enumerate(nodes) if node == 1 and idx != idx2]
        graph[idx].extend(temp)
        # or  graph[idx] = temp
    return graph

def dfs(graph, v, visited):
    visited[v] = True
    for node in graph[v]:
        if not visited[node]:
            dfs(graph, node, visited)

def solution(n, computers):
    answer = 0
    visited = [False] * n
    graph = init(n, computers)
    for i in range(n):
        if not visited[i]:
            dfs(graph, i, visited)
            answer += 1
    return answer