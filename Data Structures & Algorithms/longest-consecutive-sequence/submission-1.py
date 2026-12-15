class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        d = dict() # is it a valid starting point
        for i, num in enumerate(nums):
            if num not in d:
                if num-1 not in d:
                    d[num] = True
                else:
                    d[num] = False
                if num+1 in d:
                    d[num+1] = False
        # print(d)
        res = 0
        ongoing = True
        cnt = 0 
        for k, v in d.items():
            if v:
                cnt = 1
                res = max(res, cnt)
                next_item = k+1
                while next_item in d:
                    cnt += 1
                    res = max(res, cnt)
                    next_item += 1
            else:
                continue
        return res
                



