class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        from collections import Counter

        output = {}

        for string in strs:
            char_list = [0] * 26
            for charactor in string:
                char_list[ord(charactor)-ord('a')] += 1
            
            if tuple(char_list) in output:
                output[tuple(char_list)].append(string)
            else:
                output[tuple(char_list)] = [string]
        
        return [value for value in output.values() if len(value) > 0]
