class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        jewels = set(jewels)
        count = 0
        for x in stones:
            if x in jewels:
                count+=1
        return count 
        