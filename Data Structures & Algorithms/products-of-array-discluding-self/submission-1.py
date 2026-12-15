class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix_prod = [nums[0]]
        suffix_prod = [1] * len(nums)
        suffix_prod[-1] = nums[-1]
        for i in range(1, len(nums)):
            prefix_prod.append(prefix_prod[-1] * nums[i])
        for i in range(len(nums)-2, -1, -1):
            suffix_prod[i] = suffix_prod[i+1] * nums[i]
        output = [0] * len(nums)
        output[0] = suffix_prod[1]
        output[-1] = prefix_prod[-2]
        for i in range(1, len(output)-1):
            output[i] = prefix_prod[i-1] * suffix_prod[i+1]
        return output