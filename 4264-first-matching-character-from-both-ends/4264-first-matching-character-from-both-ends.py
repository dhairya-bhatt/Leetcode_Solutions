class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        for x in range(len(s)):
            if s[x]==s[len(s)-x-1]:
                return x
        return -1