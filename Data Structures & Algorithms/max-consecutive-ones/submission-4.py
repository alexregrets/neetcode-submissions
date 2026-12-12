class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        b = 0 
        a = nums[0]
        for x in nums:
            if x == a:
                b = b + 1
                a = x 
        return b
            
