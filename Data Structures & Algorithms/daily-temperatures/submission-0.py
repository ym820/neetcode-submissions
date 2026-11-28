class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        results = [0] * len(temperatures)

        for i, t in enumerate(temperatures):
            while len(stack) > 0 and temperatures[stack[-1]] < t:
                last_i = stack.pop()
                results[last_i] = i - last_i
            stack.append(i)
        
        return results