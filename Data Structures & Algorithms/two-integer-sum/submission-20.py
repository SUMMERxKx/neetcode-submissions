class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}

        for i in range(len(nums)):
            num = nums[i]
            c = target - num

            if c in seen:
                return [seen[c], i]
            seen[num] = i
        return[]
            

            
        