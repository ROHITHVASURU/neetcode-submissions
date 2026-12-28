class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        largest = 0
        stack = []

        for index, element in enumerate(heights):
            if not stack:
                stack.append((element, index))

            while stack and element < stack[-1][0]:
                popped = stack.pop()
                rect = index - popped[1]
                rect = popped[0] * rect

                if rect > largest:
                    largest = rect
                if not stack or element > stack[-1][0]:
                    stack.append((element, popped[1]))
                    break

            if not stack or element > stack[-1][0]:
                stack.append((element, index))
        
        for value, index in stack:
            temp = len(heights) - index
            temp *= value

            if temp > largest:
                largest = temp
        return largest


