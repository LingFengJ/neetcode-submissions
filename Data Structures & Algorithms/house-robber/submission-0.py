class Solution:
    def rob(self, nums: List[int]) -> int:
        dp = [0 for _ in range(len(nums))]
        dp[0] = nums[0]
        for i in range(1, len(nums)):
            if i -2 >= 0:
                dp[i] = max(nums[i] + dp[i-2], dp[i-1])
            else:
                dp[i] = max(nums[i], dp[i-1])
        return dp[-1]

