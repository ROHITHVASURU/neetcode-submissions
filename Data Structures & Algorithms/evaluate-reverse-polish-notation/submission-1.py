class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = {"+": lambda a,b: a+b, "-": lambda a,b: a-b, "*": lambda a,b: a*b, "/": lambda a,b: int(a/b)}
        
        for s in tokens:
            s = s.strip()

            if s not in operators:
                s = int(s)
                stack.append(s)
            elif stack:
                b = stack.pop()
                a = stack.pop()
                element = operators[s](a, b)
                stack.append(element)
        return stack[-1]
                    
