import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left, right = 1, max(piles)
        best = (left + right) // 2

        while left <= right:
            mid = (left + right) // 2

            total = 0
            for element in piles:
                total += math.ceil(element / mid)

            if total > h:
                left = mid + 1

            else:
                right = mid - 1
                best = mid
        return best