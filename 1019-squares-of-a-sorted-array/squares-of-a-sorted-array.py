class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        output=[]
        i=0
        j=len(nums)-1
        while(i<=j):
            if i==j:
                output.insert(0,nums[i]**2)
                break
            if abs(nums[i]) > abs(nums[j]):
                output.insert(0,nums[i]**2)
                i+=1
            else:
                output.insert(0,nums[j]**2)
                j-=1
        return output
            

        