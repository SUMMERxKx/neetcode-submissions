class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        l = 0
        target ={}
        slide = {}

        for i in range(len(s1)):
            target[s1[i]] = target.get(s1[i], 0) + 1
        
        for r in range(len(s2)):

            slide[s2[r]] = slide.get(s2[r], 0) + 1

            if r - l + 1 > len(s1):
                slide[s2[l]] -= 1

                if slide[s2[l]] == 0:
                    del slide[s2[l]]
                
                l += 1

            if slide == target:
                return True
        
        return False