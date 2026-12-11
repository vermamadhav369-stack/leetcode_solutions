class Solution:
    def isPalindrome(self, x: int) -> bool:
        original = x
        result = 0

        while x > 0:
            LD = x % 10
            result = result * 10 + LD
            x = x // 10

        if original == result:
            return True
        else:
            return False