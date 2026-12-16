class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        l = 0
        fixed ={}
        target = {}

        for i in range(len(s1)):
            fixed[s1[i]] = fixed.get(s1[i], 0) + 1

        for r in range(len(s2)):

            target[s2[r]] = target.get(s2[r], 0) + 1

            if r - l + 1 > len(s1):

                target[s2[l]] -= 1

                if target[s2[l]] == 0:
                    del target[s2[l]]
                
                l += 1

            if fixed == target:
                return True
        return False
        