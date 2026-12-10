class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        pre = []
        suf = []
        x=1

        for i in nums:
            pre.append(x)
            x*=i
        x=1
        for i in nums[::-1]:
            suf.insert(0,x)
            x*=i

        for i in range(len(nums)):
            nums[i] = pre[i]*suf[i]
        return nums