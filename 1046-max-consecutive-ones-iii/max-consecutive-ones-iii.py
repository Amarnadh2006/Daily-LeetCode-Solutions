class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        zero = 0
        l=0
        count = 0

        for r in range(len(nums)):
            if nums[r] == 0 :
                zero+=1

            while zero > k:
                if nums[l] == 0:
                    zero -= 1
                l += 1
            count = max(count, r - l + 1)
        return count
        