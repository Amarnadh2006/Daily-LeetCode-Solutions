class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        for x in s:
            if x in t:
                temp = t.index(x)
                t =t[temp+1::]
            else:
                return False
        return True
        