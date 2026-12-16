# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        
        start = ListNode(0)
        temp = start
        temp.next = head

        while (temp.next):
            if temp.next.val == val:
                temp.next =temp.next.next
            else:
                temp=temp.next
        
        return start.next