# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        def getKth(curr, k):
            while curr and k > 0:
                curr = curr.next
                k -= 1
            return curr
        
        dummy = ListNode(0, head)
        groupPrev = dummy

        while True:
            kNode = getKth(groupPrev, k)
            if not kNode: # end
                break
            # the next one that u might need to change the pointer
            groupNext = kNode.next 

            #reverse
            prev, curr = groupNext, groupPrev.next
            
            while curr != groupNext:
                next = curr.next
                curr.next = prev
                prev = curr
                curr = next
            
            #kth is last, now first
            temp = groupPrev.next
            groupPrev.next = kNode
            groupPrev = temp
        
        return dummy.next