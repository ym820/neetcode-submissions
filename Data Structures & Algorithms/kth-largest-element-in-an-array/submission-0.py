import random

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        k -= 1
        n = len(nums)
        while True:
            pivot = random.choice(nums)
            larger = [n for n in nums if n > pivot]
            equal_count = nums.count(pivot)
            smaller = [n for n in nums if n < pivot]

            if k < len(larger):
                nums = larger
            elif k < len(larger) + equal_count:
                return pivot
            else:
                k -= (len(larger) + equal_count)
                nums = smaller