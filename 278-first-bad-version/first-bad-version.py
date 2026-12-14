# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        l=1
        r=n

        while (l!=r):
            mid = (l+r)//2
            if isBadVersion(mid):
                r=mid-1
                if not isBadVersion(r):
                    return mid
            else:
                l = mid+1
                if isBadVersion(l):
                    return l
        return r
        