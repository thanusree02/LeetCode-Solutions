# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def oddEvenList(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        e = []
        o = []
        temp = head
        i = 0
        while temp is not None:
            if i % 2 == 0:
                  e.append(temp.val)
                  i += 1
            else:
                o.append(temp.val)
                i += 1
            temp = temp.next
        e = e[:]+o[:]
        temp = head
        i = 0
        while temp is not None:
            temp.val = e[i]
            i += 1
            temp = temp.next
        return head
        
