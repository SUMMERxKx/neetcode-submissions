class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:

        seen = set()
        cycle = set()
        cycleStart = -1
        n = len(edges)

        adj = {i :[] for i in range(1, n + 1)}
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)

        
        def dfs(node, parent):
            nonlocal cycleStart

            if node in seen:
                cycleStart = node
                return True

            seen.add(node)

            for neigh in adj[node]:
                if neigh == parent:
                    continue
                
                if dfs(neigh, node):
                    if cycleStart != -1:
                        cycle.add(node)
                    
                    if cycleStart == node:
                        cycleStart = -1

                    return True
            return False

        dfs(1,-1)
        
        for u,v in reversed(edges):
            if u in cycle and v in cycle:
                return [u,v]
        
        return []


        