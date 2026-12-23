class Solution:
    def largestSumAfterKNegations(self, nums: list[int], k: int) -> int:
        nums.sort()
        for x in range(len(nums)):
            if k==0:
                return sum(nums)
            if nums[x]<0:
                nums[x] = -(nums[x])
                k-=1
            else:
                break
        if k%2 != 0:
            x = nums.index(min(nums))
            nums[x] = -(nums[x])
        return sum(nums)


        