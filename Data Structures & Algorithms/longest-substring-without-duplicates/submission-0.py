class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        result = 0
        l = 0
        substrMap = {}

        for r in range(len(s)):
            if s[r] in substrMap:
                l = max(substrMap[s[r]]+1, l)
            substrMap[s[r]] = r
            result = max(result, r-l+1)
        
        return result
                

