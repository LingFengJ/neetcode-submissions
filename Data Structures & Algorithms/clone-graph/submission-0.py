"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        mapping = dict()
        if not node:
            return
        mapping[node] = Node(node.val)
        queue = deque()
        queue.append(node)
        while queue:
            curr = queue.popleft()
            if curr not in mapping:
                mapping[curr] = Node(curr.val)
            for nei in curr.neighbors:
                if nei not in mapping:
                    queue.append(nei)
                    mapping[nei] = Node(nei.val)
                mapping[curr].neighbors.append(mapping[nei])
        return mapping[node]




