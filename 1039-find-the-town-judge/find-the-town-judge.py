class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:
        temp = [0] * n

        for x,y in trust:
            temp[x-1]-=1
            temp[y-1]+=1
        for x in range(len(temp)):
            if temp[x]==(n-1):
                return x+1
        return -1
            
        