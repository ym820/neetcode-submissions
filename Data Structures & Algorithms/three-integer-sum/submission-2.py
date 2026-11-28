class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        sorted_nums = sorted(nums)
        output = []

        for i in range(n):
            if sorted_nums[i] > 0:
                break
            if i > 0 and sorted_nums[i] == sorted_nums[i-1]:
                continue

            l, r = i+1, n-1

            while l < r:
                if l == i:
                    l += 1
                elif r == i:
                    r -= 1
                elif sorted_nums[l] + sorted_nums[r] < -sorted_nums[i]:
                    l += 1
                elif sorted_nums[l] + sorted_nums[r] > -sorted_nums[i]:
                    r -= 1
                else:
                    output.append([sorted_nums[i], sorted_nums[l], sorted_nums[r]])
                    l += 1
                    r -= 1

                    while l < r and sorted_nums[l] == sorted_nums[l-1]:
                        l += 1
                    # while l < r and sorted_nums[r] == sorted_nums[r+1]:
                        # r -= 1
        
        return output