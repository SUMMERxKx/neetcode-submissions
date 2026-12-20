class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:

        row = len(grid)
        col = len(grid[0])
        INF = 2147483647
        q = deque()

        direction = [(0,1),(1,0),(0,-1),(-1,0)]

        for r in range(row):
            for c in range(col):
                if grid[r][c] == 0:
                    q.append((r,c))
        
        while q:
            
            r,c = q.popleft()

            for dr,dc in direction :
                nr = r + dr
                nc = c + dc

                if nr < 0 or nc < 0 or nc >= col or nr >= row:
                    continue
                
                if grid[nr][nc] == INF:
                    grid[nr][nc] = grid[r][c] + 1
                    q.append((nr,nc))
        