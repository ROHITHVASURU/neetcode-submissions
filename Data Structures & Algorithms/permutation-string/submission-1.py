from collections import defaultdict, Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        left, right = 0, len(s1)
        s1_dict = Counter(s1)
        s2_dict = Counter(s2[left : right])

        if s1_dict == s2_dict:
                return True

        for j in range(right, len(s2)):

            s2_dict[s2[j]] += 1
            s2_dict[s2[left]] -= 1
            left += 1

            if s2_dict[s2[left]] == 0:
                del s2_dict[s2[left]]

            if s1_dict == s2_dict:
                return True
            
        return False