from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(int)

        for number in nums:
            count[number] += 1
        
        count = sorted(count.items(), key=lambda item: item[1], reverse = True)

        result = []
        for i in range(k):
            result.append(count[i][0])
        
        return result




        