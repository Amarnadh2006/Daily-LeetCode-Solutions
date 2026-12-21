class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        nums = [0] * (len(edges)+1)
        for x,y in edges:
            nums[x-1]+=1
            nums[y-1]+=1
        for x in range(len(nums)):
            if nums[x] == len(edges):
                return x+1
        

        