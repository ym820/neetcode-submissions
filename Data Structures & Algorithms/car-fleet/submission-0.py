class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pair = [(p, s) for p, s in zip(position, speed)]
        pair.sort(reverse=True)
        stack = []

        for p, s in pair:
            stack.append((target - p) / s) # time takes to target
            if len(stack) >= 2 and stack[-1] <= stack[-2]: # car behind takes less time to target so they are a fleet
                stack.pop()
        
        return len(stack)