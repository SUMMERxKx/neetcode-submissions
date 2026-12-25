class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        seen = set()
        graph = {i:[] for i in range(n)}
        for node, parent in edges:
            graph[node].append(parent)
            graph[parent].append(node)

        def dfs(node, parent):

            if node in seen:
                return False
            
            seen.add(node)
            
            for neighbour in graph[node]:
                if parent == neighbour:
                    continue
                
                if not dfs(neighbour, node):
                    return False
            
            return True
        
        if not dfs(0, -1):
            return False
        
        return len(seen) == n

        