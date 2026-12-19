class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        res = 0
        row = len(grid)
        col = len(grid[0])
        seen = set()

        def dfs(r, c):
            if r < 0 or c < 0 or r >=row or c >= col or grid[r][c] == "0" or (r,c) in seen:
                return 0

            seen.add((r,c))

            dfs(r + 1,c)
            dfs(r - 1,c)
            dfs(r, c + 1)
            dfs(r, c - 1)

        for r in range(row):
            for c in range(col):
                if (r,c) not in seen and grid[r][c] != "0":
                    dfs(r,c)
                    res +=1
        return res

        
        