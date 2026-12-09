class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        hm = {}

        for i, n in enumerate(numbers):
            diff = target - n
            if diff in hm:
                return [hm[diff], i + 1]
            hm[n] = i + 1
        