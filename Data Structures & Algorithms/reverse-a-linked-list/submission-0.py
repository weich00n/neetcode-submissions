# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head
        prev = None

        while curr:
            nextNode = curr.next #None
            curr.next = prev #2
            prev = curr # 3
            curr = nextNode # None

        return prev
            
            
