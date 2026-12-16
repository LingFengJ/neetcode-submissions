"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if head == None:
            return None

        node = head
        node_to_id = dict()
        node_to_id[head] = 0
        cnt = 0
        random_list = []

        newList = Node(head.val)
        curr_new = newList
        id_to_node = dict()
        id_to_node[0] = newList

        while node.next:
            node = node.next
            cnt += 1
            
            node_to_id[node] = cnt

            new_node = Node(node.val)
            curr_new.next = new_node
            id_to_node[cnt] = new_node
            curr_new = new_node
        
        node = head
        random_node = head.random
        cnt = 0
        random_id = node_to_id[node.random] if node.random is not None else None
        random_list.append(random_id)
        while node.next:
            node = node.next
            cnt += 1
            random_node = node.random
            if random_node == None:
                random_list.append(None)
            else:
                random_list.append(node_to_id[random_node])

        for i, random_id in enumerate(random_list):
            curr_node = id_to_node[i]
            if random_id != None:
                random_node = id_to_node[random_id]
            else:
                random_node = None
            curr_node.random = random_node
        return newList



        
        
