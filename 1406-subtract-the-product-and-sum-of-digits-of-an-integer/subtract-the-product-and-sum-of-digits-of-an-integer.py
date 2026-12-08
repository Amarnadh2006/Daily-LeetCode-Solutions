class Solution(object):
    def subtractProductAndSum(self, n):
        """
        :type n: int
        :rtype: int
        """
        sum = 0
        product = 1
        while n:
            sum += n%10
            product *= n%10
            n//=10
        return product - sum
        