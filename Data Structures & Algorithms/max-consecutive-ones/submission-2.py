class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        b = 0 
        for x in nums:
            if x == 1:
                b = b + 1
            
        return b
