class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        res = 0
        vowels = {'a','e','i','o','u'}
        l = 0
        temp=0

        for r in range(len(s)):
            if s[r] in vowels:
                temp+=1
            res=max(res,temp)
            if r-l == k-1:
                if s[l] in vowels:
                    temp-=1
                l+=1
        return res



            


        



        