# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def deleteDuplicates(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """

        prev = head

        if head is None :
            return head

        curr = prev.next

        while curr is not None :
            if prev.val == curr.val :
                prev.next = curr.next

            else :
                prev = curr

            curr = curr.next

        return head
        