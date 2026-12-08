class Solution:
    def check(self, nums: list[int]) -> bool:
        count = 0
        for x in range(len(nums)-1):
            if count > 1:
                return False
            if nums[x]>nums[x+1]:
                count += 1
        if nums[-1] > nums[0]:
            count +=1
        if count > 1:
            return False
        else:
            return True

        