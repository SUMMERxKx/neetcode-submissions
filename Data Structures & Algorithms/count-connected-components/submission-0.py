class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        seen = set()
        graph = {i:[] for i in range(n)}
        count = 0

        for a,b in edges:
            graph[a].append(b)
            graph[b].append(a)

        def dfs(node):
            seen.add(node)

            for neighbour in graph[node]:
                if neighbour not in seen:
                    dfs(neighbour)

        for node in range(n):
            if node not in seen:
                dfs(node)
                count += 1
        return count