# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        stack=[]
        temp=head
        while(temp):
            stack.append(temp.val)
            temp=temp.next
        if stack == stack[-1::-1]:
            return True
        return False
            
            
