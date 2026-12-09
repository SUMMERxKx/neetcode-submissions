class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        row = len(grid)
        col = len(grid[0])

        visited = set()
        res = 0

        def dfs(r, c):

            if r < 0 or c < 0 or r >= row or c >= col or (r, c) in visited or grid[r][c] == 0:
                return 0
            
            visited.add((r,c))

            return 1 + dfs(r + 1, c) + dfs(r - 1, c) + dfs(r, c + 1) + dfs(r, c - 1)

        for r in range(row):
            for c in range(col):
                if grid[r][c] == 1 and (r, c) not in visited:
                    area = dfs(r, c)
                    res = max(res, area)
        return res
