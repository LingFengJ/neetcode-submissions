# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        return self.helper(root)[0]
    def helper(self, root):
        if not root:
            return True, 0
        left, right = 0, 0
        templ, tempr = [True, 0], [True, 0]
        if root.left:
            templ = self.helper(root.left)
            left = 1 + templ[1]
        if root.right:
            tempr = self.helper(root.right)
            right = 1 + tempr[1]
        return (abs(left-right)<=1 and templ[0] and tempr[0], max(left, right))