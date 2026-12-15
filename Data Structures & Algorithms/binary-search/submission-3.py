class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums)-1
        if left==right:
            return 0 if nums[left] == target else -1
        while left <= right:
            mid = (left+right)//2
            if nums[mid] == target:
                return mid
            elif nums[mid] > target:
                right = mid if right != mid else right-1
            else:
                left = mid if left != mid else left+1
        return -1

