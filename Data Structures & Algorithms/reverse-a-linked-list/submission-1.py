# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        cur = head
        nxt = None 
        prev = None 
        while cur:
            nxt = cur.next
            cur.next = prev 
            #last node processed was cur
            prev = cur 
            #current node now becomes the next node
            cur = nxt
        return prev