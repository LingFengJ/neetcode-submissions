class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        from collections import defaultdict
        
        n = len(nums)
        left = 0
        right = n-1

        def twosum(arr, target):
            d = defaultdict(int)
            for i in range(len(arr)):
                d[arr[i]] += 1
            ans = []
            for el in arr:
                residual = target - el
                if residual != el and residual in d:
                    ans.append([residual, el])
                elif residual == el and d[residual] > 1:
                    ans.append([residual, el])
            return ans
            



        # nums.sort()
        final = set()
        for i in range(n):
            t = -nums[i]
            temp = twosum(nums[i+1:], t)
            if temp:
                for el in temp:
                    final.add(
                        tuple(
                        sorted(
                            [nums[i]] + el
                            )
                        )
                    )
        return [list(triple) for triple in final]


        