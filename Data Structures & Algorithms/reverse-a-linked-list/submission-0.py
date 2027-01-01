# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return head
        
        previous_node = None
        next_node = None
        crr = head

        while crr:
            next_node = crr.next
            crr.next = previous_node
            previous_node = crr
            crr = next_node
        
        head = previous_node
        return head