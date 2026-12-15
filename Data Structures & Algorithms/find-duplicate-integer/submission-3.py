class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        for i in range(len(nums)):
            curr = abs(nums[i])
            if nums[curr-1] < 0:
                return curr
            else:
                nums[curr-1]  *= -1
        return 0