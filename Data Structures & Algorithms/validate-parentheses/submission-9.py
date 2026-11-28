class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 == 1:
            return False
        stack = []
        open_p = {'(':')', '[':']', '{':'}'}

        for c in s:
            if c in open_p:
                stack.append(open_p[c])
            elif not stack or stack.pop() != c:
                return False
        
        return not stack