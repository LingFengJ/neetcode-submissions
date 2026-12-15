### Facebook
from typing import List
class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()

        def backtrack(curr, i):
            if i >= len(nums):
                res.append(curr[:])
                return
            
            curr.append(nums[i])            
            backtrack(curr, i + 1)
            
            while i+1 < len(nums) and nums[i]==nums[i+1]:
                i += 1
            curr.pop()
            backtrack(curr, i + 1)
        backtrack([], 0)
        return res