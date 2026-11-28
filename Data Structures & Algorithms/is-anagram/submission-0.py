class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False


        total_counts = len(s)
        char_count = {}
        for i in s:
            if i not in char_count:
                char_count[i] = 1
            else:
                char_count[i] += 1

        for j in t:
            if j in char_count:
                char_count[j] -= 1
                total_counts -= 1
                if char_count[j] < 0 or total_counts < 0:
                    return False
            else:
                return False
        
        return True
