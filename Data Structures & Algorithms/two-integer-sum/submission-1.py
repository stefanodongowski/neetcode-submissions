class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = dict()
        for i, n in enumerate(nums):
            match = target - n
            if match in seen:
                return [seen[match], i]
            if n not in seen:
                seen[n] = i