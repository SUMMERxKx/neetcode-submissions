class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        row = len(heights)
        col = len(heights[0])
        seen = set()
        atlantic = set()
        pacific = set()
        prevHeight = 0
        res = []

        def dfs(r,c, seen, prevHeight):
            if r < 0 or c < 0 or r >= row or c >= col or (r,c) in seen or heights[r][c] < prevHeight:
                return 
            seen.add((r,c))

            dfs(r + 1, c, seen, heights[r][c])
            dfs(r - 1, c, seen, heights[r][c])
            dfs(r, c + 1, seen, heights[r][c])
            dfs(r, c - 1, seen, heights[r][c])

        for r in range(row): 
            dfs(r, 0, pacific, heights[r][0])
            dfs(r, col - 1, atlantic , heights[r][col - 1])

        for c in range(col):
            dfs(0, c, pacific, heights[0][c])
            dfs(row - 1, c, atlantic, heights[row - 1][c])
        
        for r in range(row):
            for c in range(col):
                if (r,c) in atlantic and (r,c) in pacific:
                    res.append((r,c))
        return res
                                    
        
        
        