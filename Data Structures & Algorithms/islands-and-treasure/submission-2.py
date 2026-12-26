class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        INF = 2147483647
        row = len(grid)
        col = len(grid[0])
        q = deque()

        directions = [(0,1), (0, -1), (1,0), (-1,0)]

        for r in range(row):
            for c in range(col):
                if grid[r][c] == 0:
                    q.append((r,c))
        
        while q:
            r,c = q.popleft()

            for dr, dc in directions:
                nr = r + dr
                nc = c + dc

                if nr < 0 or nc < 0 or nr >= row or nc >= col:
                    continue
                
                if grid[nr][nc] == INF:
                    grid[nr][nc] = grid[r][c] + 1
                    q.append((nr,nc))
                

        