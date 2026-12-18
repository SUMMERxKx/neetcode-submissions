class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        l, r = 1, max(piles)
        res = r

        while l <= r:
            mid = (l + r)//2

            hour = 0

            for pile in piles:
                hour += math.ceil(pile/mid)

            if hour > h:
                l = mid + 1
            else:
                res = mid
                r = mid - 1

        return res

        

        