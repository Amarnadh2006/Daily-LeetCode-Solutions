# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def numComponents(self, head: ListNode | None, nums: list[int]) -> int:
        count = 0
        visited=0
        temp = head
        nums = set(nums)

        while temp:
            if temp.val in nums:
                if visited == 0:
                    count +=1
                visited = 1
            else:
                visited = 0

            temp = temp.next
        return count
        