class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        left = 0
        result = 0

        for right in range(1, len(prices)):

            temp = prices[right] - prices[left]
            if temp > result:
                result = temp

            elif prices[left] > prices[right]:
                left = right

        return result
