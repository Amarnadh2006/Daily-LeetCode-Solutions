class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:

        hash_map = {}

        for x in range(len(nums)):
            if nums[x] not in hash_map:
                hash_map[nums[x]] = x
            else:
                if abs(x - hash_map[nums[x]] ) <= k:
                    return True
                hash_map[nums[x]] = x
        return False
        