# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        
        if not lists or len(lists) == 0:
            return None
        # merge
        def merge(ls, l,r):
            if l == r:
                return ls[l]
            
            if l > r:
                return
            
            mid = (l + r) // 2

            # [[1]. [2]. [3]]
            left = merge(ls, l, mid) 
            right = merge(ls, mid+1, r)
            return sort(left, right)
        
        # sort
        def sort(l1, l2):
            dummy = ListNode(-1)
            curr = dummy

            while l1 and l2:
                if l1.val < l2.val:
                    curr.next = l1
                    l1 = l1.next
                else:
                    curr.next = l2
                    l2 = l2.next
                
                curr = curr.next
            
            if l1:
                curr.next = l1
            else:
                curr.next = l2

            return dummy.next
        
        return merge(lists, 0, len(lists) - 1)