class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        from collections import defaultdict

        graph = defaultdict(list)
        degree = defaultdict(int)

        # Build graph and calculate in-degree/out-degree
        for u, v in pairs:
            graph[u].append(v)
            degree[u] += 1
            degree[v] -= 1

        # Find starting node
        start = pairs[0][0]

        for node in degree:
            if degree[node] == 1:
                start = node
                break

        result = []

        def dfs(node):
            while graph[node]:
                next_node = graph[node].pop()
                dfs(next_node)

            result.append(node)

        dfs(start)

        result.reverse()

        # Convert node sequence into pairs
        answer = []

        for i in range(len(result) - 1):
            answer.append([result[i], result[i + 1]])

        return answer