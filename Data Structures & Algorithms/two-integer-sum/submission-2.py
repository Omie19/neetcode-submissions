class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nm = {}

        for i, n in enumerate(nums):
            diff = target - n
            if diff in nm:
                return [nm[diff], i]
            nm[n] = i
        
        