class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        set_version = set(nums)
        longest = 0

        for num in set_version:
            if num - 1 not in set_version:
                curr_len = 0
                element = num
                while element in set_version:
                    curr_len += 1
                    element += 1
                longest = max(longest, curr_len)
        return longest