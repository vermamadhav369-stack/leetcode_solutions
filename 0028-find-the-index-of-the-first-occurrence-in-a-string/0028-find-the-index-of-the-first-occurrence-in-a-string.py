class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        
        n = len(haystack) #9
        m = len(needle) #3

        for i in range(n - m + 1):
            for j in range(m):

                if haystack[i + j] != needle[j]:
                    break

            else:
                return i

        return -1