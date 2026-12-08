from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(int)

        for number in nums:
            count[number] += 1

        #bucket sort
        bucket = [[] for _ in range(len(nums)+1)]
        for key, value in count.items():
            bucket[value].append(key)
        
        result = []
        for freq in range(len(bucket) - 1, 0, -1):
            result.extend(bucket[freq])
            if len(result) >= k:
                return result[:k]
        




        