class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        if len(nums)<3:
            return len(nums)


        for i in range(len(nums)-2):
            j = i+2
           
            while nums[i] == nums[j]:
                nums.remove(nums[i])
                nums.append('x')
                
            if nums[j] == "x" :
                return j
            
            
        return j+1
            
            