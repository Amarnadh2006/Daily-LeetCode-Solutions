class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        a = list(t)
        for x in s:
            a.remove(x)
        return str(a[0])
        