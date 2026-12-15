from functools import cache
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        @cache
        def dfs(i, can_buy):
            if (i>=len(prices)):
                return 0
            if can_buy:
                res = max(
                    dfs(i+1, not can_buy) - prices[i],
                    dfs(i+1, can_buy)
                )
            else:
                res = max(
                    prices[i]+dfs(i+2, not can_buy),
                    dfs(i+1, can_buy)
                )
            return res
        return dfs(0, True)