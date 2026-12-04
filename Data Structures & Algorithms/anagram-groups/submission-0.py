from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = defaultdict(list)

        for word in strs:
            new_word = str(sorted(word))
            seen[new_word].append(word)

        return [element for element in seen.values()]

