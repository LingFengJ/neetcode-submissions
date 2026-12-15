class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        ans = 0
        # profit = [0] * len(prices)
        #smallest_so_far = float("infinity")
        biggest_so_far = float("-infinity")
        for i in range(len(prices)-1, -1, -1):
            curr = prices[i]
            ans = max(ans, biggest_so_far-curr)
            # print(ans)
            biggest_so_far = max(biggest_so_far, curr)
        
        # print(profit)
        return ans
        