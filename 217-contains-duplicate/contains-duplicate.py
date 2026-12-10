class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        hash_map = {}

        for x in nums:
            if x not in hash_map:
                hash_map[x] = 0
            else:
                return True
        return False