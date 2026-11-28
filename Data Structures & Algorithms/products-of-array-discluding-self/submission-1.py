class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zero_count = 0
        prod = 1

        for num in nums:
            if num == 0:
                zero_count += 1
            else:
                prod *= num
        
        res = [0] * len(nums)

        for i, num in enumerate(nums):
            if zero_count == 1:
                if num == 0:
                    res[i] = prod
            elif zero_count == 0:
                res[i] = prod // num
        
        return res
