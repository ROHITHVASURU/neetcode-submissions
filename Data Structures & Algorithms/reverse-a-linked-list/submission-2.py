# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        
        previous_node, crr = None, head

        while crr:
            next_node = crr.next
            crr.next = previous_node
            previous_node = crr
            crr = next_node
        
        return previous_node