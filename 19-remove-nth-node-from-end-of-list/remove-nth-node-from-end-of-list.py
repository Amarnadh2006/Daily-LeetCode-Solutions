# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:

        start = ListNode(-1)
        tar = start
        dummy=start
        start.next = head

        for x in range(n):
            start = start.next

        while start.next:
            tar = tar.next
            start = start.next
        tar.next = tar.next.next
        return dummy.next
            