"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        seen = {}

        def dfs(node):
            if not node:
                return None

            if node in seen:
                return seen[node]
            
            copy = Node(node.val)

            seen[node] = copy

            for neighbhour in node.neighbors:
                copyN = dfs(neighbhour)
                copy.neighbors.append(copyN)
            return copy
        return dfs(node)            
            