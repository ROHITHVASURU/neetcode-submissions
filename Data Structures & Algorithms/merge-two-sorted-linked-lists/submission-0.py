# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
       
        if not list1: return list2
        if not list2: return list1

        crr_1 = list1
        crr_2 = list2

        dummy = ListNode()
        new = dummy

        while crr_1 and crr_2:

            if crr_1.val <= crr_2.val:
                new.next = crr_1
                new = new.next
                crr_1 = crr_1.next
            else:
                new.next = crr_2
                new = new.next
                crr_2 = crr_2.next


        new.next = crr_1 if crr_1 else crr_2
        return dummy.next








