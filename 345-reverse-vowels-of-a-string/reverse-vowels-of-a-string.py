class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = {'a','e','i','o','u','A','E','I','O','U'}
        st = list(s)
        i=0
        j=len(st)-1
        while i<j:
            if st[i] not in vowels:
                i+=1
            elif st[j] not in vowels:
                j-=1
            else:
                st[i],st[j] = st[j],st[i]
                i+=1 
                j-=1
        return "".join(st)
        