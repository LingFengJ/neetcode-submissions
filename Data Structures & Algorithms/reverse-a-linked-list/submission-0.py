from typing import Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
from copy import deepcopy
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return head

        # curr = head
        # succ = head.next
        # curr.next = None
        # while succ:
        #     nxt = succ
        #     temp = succ.next
        #     succ.next = curr

        #     succ = temp
        #     curr = nxt
        # return curr

        res = None
        def rec(prev, curr):
            nonlocal res
            if not curr:
                res = prev
                return prev
            new_head = rec(curr, curr.next)
            new_head.next = prev
            return prev
        rec(None, head)
        return res
        