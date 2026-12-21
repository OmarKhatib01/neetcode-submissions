# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if not head:
            return []
        dummy = ListNode(0, head)
        slow, fast = dummy, head        
        # move fast by n nodes so when 
        # it gets to end slow is nth node form end
        while n > 0:
            fast = fast.next
            n -= 1
        
        while fast:
            slow = slow.next
            fast = fast.next
    
        # slow is nth node from end
        slow.next = slow.next.next
        return dummy.next
        
