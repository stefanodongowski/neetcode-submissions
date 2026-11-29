class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = []
        total_product = 1
        has_zero = False
        has_multiple_zeroes = False
        for n in nums:
            if n == 0:
                if has_zero:
                    has_multiple_zeroes = True
                has_zero = True
            else:
                total_product *= n
        
        for n in nums:
            if has_multiple_zeroes:
                res.append(0)
            elif n != 0 and has_zero:
                res.append(0)
            elif n == 0:
                res.append(total_product)
            else:
                res.append(total_product // n)

        return res