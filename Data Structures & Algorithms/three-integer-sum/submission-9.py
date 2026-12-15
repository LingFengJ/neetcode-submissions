class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        ans = 0
        final = []
        d = defaultdict(int)
        for el in nums:
            d[el] += 1
        
        def two_sum(i, target):
            ans = []

            d = defaultdict(int)
            for el in nums[i+1:]:
                d[el] += 1

            for j in range(i+1, len(nums)):
                complement = target - nums[j]
                if j > i + 1 and nums[j] == nums[j-1]:
                    continue
                if (d[complement] > 0 and complement != nums[j]) or \
                    (complement == nums[j] and d[complement] > 1):
                    ans.append([nums[j], complement])
                    d[complement] = 0
                    d[nums[j]] = 0
            # print("ans", ans)
            return ans
                    
        for i in range(len(nums)-2):
            if nums[i] > 0:
                continue ## impossible to get 0
            elif i >= 1 and nums[i] == nums[i-1]:
                continue
            else:
                target = -nums[i]
                temp = two_sum(i, target)
                for el in temp:
                    final.append([nums[i]] + el)
        return final


            