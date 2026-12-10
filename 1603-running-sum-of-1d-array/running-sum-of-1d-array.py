class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        sum=0
        for x in range(len(nums)):
            sum+=nums[x]
            nums[x]=sum
        return nums 
        