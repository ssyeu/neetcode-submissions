# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        
        curr = head
        n = 0

        while curr:
            curr = curr.next
            n += 1
        
        curr = head
        m = n // 2

        while curr and m != 0:
            curr = curr.next 
            m -= 1
        
        return curr