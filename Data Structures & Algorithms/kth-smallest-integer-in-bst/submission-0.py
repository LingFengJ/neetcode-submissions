# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        def helper(node):
            if node == None:
                return []
            # if not node.left and not node.right:
            #     # I am a leaf
            #     return [node.val]
            x = helper(node.left)
            y = helper(node.right)
            final = x + [node.val] + y
            return final
        
        mylist = helper(root)
        return mylist[k-1]
            

