# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        left = []
        right = []
        if not p and not q:
            return True
        if (not p and q) or (not q and p):
            return False
        left_queue = deque([p])
        right_queue = deque([q])
        left.append(p.val)
        right.append(q.val)
        while left_queue:
            curr = left_queue.popleft()
            if curr.left:
                left_queue.append(curr.left)
                left.append(curr.left.val)
            else:
                left.append('x')
            if curr.right:
                left_queue.append(curr.right)
                left.append(curr.right.val)
            else:
                left.append('x')

        while right_queue:
            curr = right_queue.popleft()
            if curr.left:
                right_queue.append(curr.left)
                right.append(curr.left.val)
            else:
                right.append('x')
            if curr.right:
                right_queue.append(curr.right)
                right.append(curr.right.val)
            else:
                right.append('x')
        # print(left)
        # print(right)
        return left == right
        
                
