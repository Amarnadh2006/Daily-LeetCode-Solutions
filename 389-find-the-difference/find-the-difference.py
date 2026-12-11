class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        hash_map = {}

        for x in s:
            hash_map[x] = hash_map.get(x,0)+1
        for x in t:
            if x not in hash_map or hash_map[x] == 0:
                return x
            hash_map[x] -=1
        



        