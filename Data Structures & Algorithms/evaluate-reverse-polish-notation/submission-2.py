class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        def operate(val1, val2, operator):
            if operator == '+':
                return val1+val2
            if operator == '-':
                return val1-val2
            if operator == '*':
                return val1*val2
            if operator == '/':
                return int(val1/val2)
        stack = []
        operators = '+-*/'

        for token in tokens:
            if token in operators:
                val2 = stack.pop()
                val1 = stack.pop()
                res = operate(val1, val2, token)
                stack.append(res)
            else:
                stack.append(int(token))
        
        return stack[0]

