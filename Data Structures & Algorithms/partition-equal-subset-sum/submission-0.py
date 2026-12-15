class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        d = dict()
        total = sum(nums)
        if total%2 == 1:
            return False
        else:
            target = total // 2
        
        def dfs(left_sum, right_sum, i):
            # if i>=len(nums):
            #     return left_sum == right_sum
            # if left_sum > target or right_sum > target:
            #     return False
            if i>=len(nums):
                return left_sum == target
            if left_sum > target or right_sum > target:
                return False
            state = (left_sum)
            if state in d:
                return d[state]
            res1 = dfs(left_sum+nums[i], right_sum, i+1)
            res2 = dfs(left_sum, right_sum+nums[i], i+1)
            d[state] = res1 or res2
            return d[state]
        return dfs(0, 0, 0)