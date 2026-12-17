class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:

        m = len(s1)
        n = len(s2)
        memo = {}

        if m + n != len(s3):
            return False

        def dfs(i, j):

            if m == i and n ==j:
                return True
            
            if (i,j) in memo:
                return memo[(i,j)]
            
            if i < m and s1[i] == s3[i + j]:
                if dfs(i + 1, j):
                    memo[(i,j)] = True
                    return True
            
            if j < n and s2[j] == s3[i + j]:
                if dfs(i, j + 1):
                    memo[(i,j)] = True
                    return True
            memo[(i,j)] = False
            return False
        return dfs(0,0)
            
