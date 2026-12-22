class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        if len(cost) == 2:
            return min(cost[0],cost[1])
        cost.append(0)
        for x in range(2,len(cost)):
            cost[x] = min(cost[x-1],cost[x-2]) + cost[x]
        return cost[-1]
            
