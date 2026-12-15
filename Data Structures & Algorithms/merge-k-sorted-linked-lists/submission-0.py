# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        def compare():
            # return min(lists, key=lambda x: x.val)
            best = -1
            min_val = float("inf")
            for i in range(len(lists)):
                if lists[i] and lists[i].val < min_val:
                    best = i
                    min_val = lists[i].val
            return best
        # mylist = final = compare()
        mylist = ListNode()
        final = mylist
        index = compare()
        if index == -1:
            return 
        head = lists[index]
        mylist.val = head.val
        lists[index] = lists[index].next
        # print(id(mylist), id(head))
        # print(mylist, head)
        # k = 0
        while True:
            # k += 1
            # print(mylist)
            curr_min_index = compare()
            if curr_min_index == -1:
                return final
            
            mylist.next = ListNode(val=lists[curr_min_index].val)
            mylist = mylist.next
            lists[curr_min_index] = lists[curr_min_index].next
            
            
        

