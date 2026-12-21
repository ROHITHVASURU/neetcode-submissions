class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleared = "".join(c.lower() for c in s if c.isalnum())
        print(cleared)

        left, right = 0, len(cleared) - 1
        while left < right:
            if cleared[left] != cleared[right]:
                return False
            left += 1
            right -= 1
        return True