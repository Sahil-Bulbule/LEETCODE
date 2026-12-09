# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reorderList(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: None Do not return anything, modify head in-place instead.
        """

        slow = head
        fast = head 

        if not head :
            return head

        while fast.next is not None and fast.next.next is not None :
            slow = slow.next
            fast = fast.next.next

        curr = slow.next
        slow.next = None 
        prev = None 

        while curr is not None :
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node

        curr1 = head
        curr2 = prev

        while curr2 is not None :
            next1 = curr1.next
            next2 = curr2.next

            curr1.next = curr2
            curr2.next = next1

            curr1 = next1
            curr2 = next2


        