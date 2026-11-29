class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0

        num_set = set(nums)
        max_len = 1
        seen = set()
        for i, n in enumerate(nums):
            if n - 1 in num_set or n in seen:
                continue
            curr_len = 1
            while nums[i] + curr_len in num_set:
                curr_len += 1
            max_len = max(max_len, curr_len)

        return max_len
            

