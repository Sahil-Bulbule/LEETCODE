# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def mergeTwoLists(self, list1, list2):
        """
        :type list1: Optional[ListNode]
        :type list2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """

        dummy = ListNode (-1)
        tail = dummy
        l1 = list1 
        l2 = list2

        while l1 is not None and l2 is not None :
            if l1.val < l2.val :
                tail.next = l1
                l1 = l1.next
                tail = tail.next

            else :
                tail.next = l2
                l2 = l2.next
                tail = tail.next

        tail.next = l1 if l1 else l2

        return dummy.next





        