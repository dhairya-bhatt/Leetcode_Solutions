# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        r,l=1,n
        while l>r:
            m = int (r+(l-r) /2)
            if isBadVersion(m):
                l=m
            else:
                r=m+1
        return r
