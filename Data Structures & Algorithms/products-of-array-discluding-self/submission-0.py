class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix_prod = [1] * n
        suffix_prod = [1] * n
        prefix_prod[0] = nums[0]
        suffix_prod[-1] = nums[-1]
        for i in range(1, n):
            prefix_prod[i] = prefix_prod[i-1] * nums[i]
        for i in range(n-2, -1, -1):
            suffix_prod[i] = suffix_prod[i+1] * nums[i]
        # print(prefix_prod)
        # print(suffix_prod)
        ans = [1] * n
        for i in range(n):
            if i == 0:
                ans[i] = suffix_prod[i+1]
            elif i == n-1:
                ans[i] = prefix_prod[i-1]
            else:
                ans[i] = prefix_prod[i-1] * suffix_prod[i+1]
        return ans