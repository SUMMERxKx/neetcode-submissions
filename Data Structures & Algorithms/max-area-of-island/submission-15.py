class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        row = len(grid)
        col = len(grid[0])

        visited = set()
        res = 0


    

        def dfs(r, c):

            if r < 0 or c < 0 or r >= row or c >= col or (r,c) in visited or grid[r][c] == 0:
                return 0

            visited.add((r,c))


            a1 = dfs(r + 1, c)
            print(a1)
            a2 = dfs(r - 1, c)
            a3 = dfs(r, c + 1)
            a4 = dfs( r, c - 1)

            return 1 + a1 + a2 + a3 + a4
        

        for r in range(row):
            for c in range(col):
                if grid[r][c] == 1 and (r,c) not in visited:
                    area = dfs(r,c)
                    res = max(res, area)

        return res
