class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        min_cost = [0 for _ in range(len(cost)+1)]

        min_cost[0] = 0
        min_cost[1] = 0
        # cost = cost + [0]

        for i in range(2, len(cost)+1):
            min_cost[i] = min(min_cost[i-2] + cost[i-2], min_cost[i-1] + cost[i-1])
        print(min_cost)
        return min_cost[-1]