class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        stack = []

        for i, value in enumerate(temperatures):
            while stack and temperatures[stack[-1]] < value:
                j = stack.pop()
                result[j] = i - j 
            stack.append(i)
        return result