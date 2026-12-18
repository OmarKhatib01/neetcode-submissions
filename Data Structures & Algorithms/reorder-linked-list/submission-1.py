# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # slow is mid point
        second = slow.next
        # set first half next to none
        slow.next = None

        # reverse second
        prev, cur = None, second
        while cur:
            temp = cur.next
            cur.next = prev
            prev = cur
            cur = temp
        
        # prev is beginning of second reversed
        # merge first (head)
        first, second = head, prev
        while first and second:
            t1, t2 = first.next, second.next
            first.next, second.next = second, first.next
            second, first = t2, t1



