import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left, right = 1, max(piles)
        previous_mid = (left + right) // 2

        while left <= right:
            mid = (left + right) // 2

            total = 0
            for element in piles:
                total += math.ceil(element / mid)

            if total > h:
                left = mid + 1

            elif total <= h:
                right = mid - 1
                previous_mid = mid
        return previous_mid