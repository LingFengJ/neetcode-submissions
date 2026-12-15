class Solution:
    def maxArea(self, heights: List[int]) -> int:
       n = len(heights)
       left = 0
       right = n-1
       best = 0
       while left < right:
        area = (right-left) * min(heights[left], heights[right])
        #print(area)
        best = max(area, best)
        if heights[left] > heights[right]:
            right -= 1
        else:
            left += 1
        
       return best
        


