class Solution(object):
    def copyRandomList(self, head):
        if head is None:
            return None

        d = {}
        temp = head

        while temp:
            d[temp] = Node(temp.val)
            temp = temp.next

        temp = head

        while temp:
            d[temp].next = d.get(temp.next)
            d[temp].random = d.get(temp.random)
            temp = temp.next

        return d[head]
