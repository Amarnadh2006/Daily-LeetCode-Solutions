class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        hash_map = {}
        for x in nums:
            hash_map[x] = hash_map.get(x,0)+1
        
        for y in list(hash_map.keys()):
            if hash_map[y]==1:
                return y
        