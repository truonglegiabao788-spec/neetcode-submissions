# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if head is None:
            return head 
        cur = head
        get_len = 0
        while cur:
            get_len +=1
            cur = cur.next 
        if n == get_len:
            head = head.next
            return head 
        
        if get_len == 1:
            return None 
        if n == 1 and get_len != 1:
            cur = head
            while cur and cur.next:
                if cur.next.next is None: # 1 -> 2 -> 3 - > 4 - > None
                    cur.next = cur.next.next
                cur = cur.next
            return head 
        def reverse_ll(head):
            prev = None 
            cur = head
            while cur:
                nxt = cur.next
                cur.next = prev
                prev = cur 
                cur = nxt
            
            return prev
        
        head = reverse_ll(head)
        count = 1
        cur = head
        while count < n - 1:
            count +=1
            cur = cur.next
        target_node = cur.next
        head = reverse_ll(head)
        cur = head
        while cur and cur.next:
            if cur.next is target_node:
                cur.next = cur.next.next
            cur = cur.next
        
        return head 

















        