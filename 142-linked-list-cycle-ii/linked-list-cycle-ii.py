# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head:
            hash_map={}
            temp = head
            count = 0
            while(temp):
                if temp not in hash_map:
                    hash_map[temp] = count
                else:
                    return temp
                temp=temp.next
                count+=1
        return None


