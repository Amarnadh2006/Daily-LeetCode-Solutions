class Solution:
    def maximumUnits(self, boxTypes: list[list[int]], truckSize: int) -> int:
        boxTypes.sort(key=lambda x : x[1],reverse=True)
        res=0
        for y in range(len(boxTypes)):
            if boxTypes[y][0] < truckSize:
                res += ( boxTypes[y][1] * boxTypes[y][0] )
                truckSize-=boxTypes[y][0]
            else:
                res += (truckSize * boxTypes[y][1] )
                break
        return res

        
        