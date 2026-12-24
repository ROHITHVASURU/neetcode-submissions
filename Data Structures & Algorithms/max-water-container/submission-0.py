class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        current_best = 0

        while left < right:
            height = min(heights[left], heights[right])
            width = right - left
            volume = height * width

            if volume > current_best:
                current_best = volume

            if heights[left] > heights[right]:
                right -= 1
            elif heights[right] > heights[left]:
                left += 1
            else:
                left += 1
                right -= 1
        return current_best