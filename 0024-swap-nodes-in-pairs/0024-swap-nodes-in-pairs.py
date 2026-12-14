# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def swapPairs(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        d=ListNode(0)
        d.next=head
        p=d
        while p.next and p.next.next:
            first=p.next
            sec=first.next
            p.next=sec
            first.next=sec.next
            sec.next=first
            p=first
        return d.next    