from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(int)

        for number in nums:
            count[number] += 1

        count = sorted(count.items(), key=lambda x: x[1], reverse=True)

        return [num for num, cnt in count[:k]]
        




        