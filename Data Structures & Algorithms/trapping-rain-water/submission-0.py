class Solution:
    def trap(self, height: List[int]) -> int:
        best = max(height)
        ans = 0
        for i in range(1, best+1):
            left, right = -1, -1
            for j, el in enumerate(height):
                if el >= i:
                    if left == -1:
                        left = j
                    elif right == -1: ## left is already assigned
                        right = j
                        base = (right - left) - 1
                        ans += base 
                        left = right
                        right = -1
        return ans