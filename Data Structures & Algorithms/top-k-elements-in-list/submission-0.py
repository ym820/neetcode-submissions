class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import Counter
        count_map = Counter(nums)
        groups = [None] * (len(nums) + 1)

        for num, count in count_map.items():
            if groups[count]:
                groups[count].append(num)
            else:
                groups[count] = [num]
        
        output = []

        for i in range(len(groups)-1, 0, -1):
            if groups[i] is None:
                continue

            if len(groups[i]) > k:
                return output + groups[i][:k]
            
            else:
                output += groups[i]
                k -= len(groups[i])
        
        return output

