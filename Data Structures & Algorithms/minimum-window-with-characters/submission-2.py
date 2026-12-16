class Solution:
    def minWindow(self, s: str, t: str) -> str:
        
        l = 0
        res = ""
        resLen = float("inf")
        fixed = {}
        slide = {}

        for i in range(len(t)):
            fixed[t[i]] = fixed.get(t[i], 0) + 1

        need = len(fixed)
        have = 0

        for r in range(len(s)):

            slide[s[r]] = slide.get(s[r], 0) + 1

            if s[r] in fixed and slide[s[r]] == fixed[s[r]]:
                have += 1
            
            while have == need:

                if r - l + 1 < resLen:
                    resLen = r - l + 1
                    res = s[l:r + 1]
                
                slide[s[l]] -= 1
                
                if s[l] in fixed and slide[s[l]] < fixed[s[l]]:
                    have -= 1

                l += 1


        return res




        