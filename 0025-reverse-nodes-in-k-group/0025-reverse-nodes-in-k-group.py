class Solution(object):
    def reverseKGroup(self, head, k):
        if not head or k == 1:
            return head

        dummy = ListNode(0)
        dummy.next = head
        prev = dummy

        while True:
            end = prev

            for _ in range(k):
                end = end.next

                if not end:
                    return dummy.next

            first = prev.next
            curr = first.next

            for _ in range(k - 1):
                first.next = curr.next
                curr.next = prev.next
                prev.next = curr
                curr = first.next

            prev = first

        return dummy.next

        