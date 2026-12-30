# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy_head = ListNode()
        curr_node = dummy_head
        pointer_1 = list1
        pointer_2 = list2

        while pointer_1 and pointer_2:
            if pointer_1.val <= pointer_2.val:
                curr_node.next = pointer_1
                pointer_1 = pointer_1.next
            else:
                curr_node.next = pointer_2
                pointer_2 = pointer_2.next
            
            curr_node = curr_node.next
        
        if pointer_1:
            curr_node.next = pointer_1
        else:
            curr_node.next = pointer_2

        return dummy_head.next