class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        myset = set(nums)

        res = 0

        for el in myset:
            if el-1 not in myset:
                cnt = 1
                next_item = el+1
                while next_item in myset:
                    cnt += 1 
                    next_item += 1
                res = max(res, cnt)
        return res