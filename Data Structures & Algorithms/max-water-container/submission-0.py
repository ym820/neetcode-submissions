class Solution:
    def maxArea(self, heights: List[int]) -> int:
        output = 0
        N = len(heights)
        l, r = 0, N-1

        while l < r:
            amount = min(heights[l], heights[r]) * (r - l)
            output = max(output, amount)
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        
        return output
