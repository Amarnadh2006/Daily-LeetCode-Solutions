class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        max_num=0
        c=0
        for x in nums:
            if x==1:
                c+=1
            else:
                max_num = max(max_num,c)
                c=0
        max_num = max(max_num,c)
        return max_num


        