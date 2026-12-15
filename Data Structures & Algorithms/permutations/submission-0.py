class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        n = len(nums)
        def backtrack(curr, used):
            if len(curr) == n:
                res.append(curr[:])
                return
            
            for i in range(n):
                if not used[i]:
                    used[i] = True
                    curr.append(nums[i])
                    backtrack(curr, used)

                    used[i] = False
                    curr.pop()
        backtrack([], [False for _ in range(n)])
        return res
