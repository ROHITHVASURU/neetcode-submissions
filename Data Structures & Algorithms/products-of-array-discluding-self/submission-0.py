class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        left = [1] * n
        right = [1] * n
        running = 1

        for i in range(n):
            left[i] = running
            running *= nums[i]

        running = 1
        
        for j in range(n-1, -1, -1):
            right[j] = running
            running *= nums[j]
        
        return [left[i]*right[i] for i in range(n)]
        