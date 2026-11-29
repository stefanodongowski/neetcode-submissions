class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0

        num_set = set(nums)
        longest_seq_len = 1
        seen = set()
        for num in nums:
            if num in seen or num - 1 in seen:
                continue
            seen.add(num)
            current_seq_len = 1
            end_of_seq = num
            while (end_of_seq + 1 in num_set):
                current_seq_len += 1
                end_of_seq += 1
                seen.add(end_of_seq)
            longest_seq_len = max(longest_seq_len, current_seq_len)

        return longest_seq_len
            

