class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = []
        total = 1
        zero_count = 0
        for n in nums:
            if n != 0:
                total *= n
            else:
                zero_count += 1
        for n in nums:
            if zero_count > 1:
                return [0] * len(nums)
            if n != 0:
                if zero_count > 0:
                    result.append(0)
                else:
                    result.append(int(total/n))
            else:
                result.append(total)
            
        return result