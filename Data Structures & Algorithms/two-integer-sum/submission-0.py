class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, x in enumerate(nums):
            if target - x in seen:
                a = (seen[target - x], i )
                return list(a)
            seen[x] = i 

                            

            

