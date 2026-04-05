# Definition for singly-linked list node
class ListNode:
    def __init__(self, val=0, next=None):
        # 'val' stores the node's data
        self.val = val
        # 'next' stores a reference (pointer) to the next node in the list
        self.next = next


class Solution:
    def middleNode(self, head: ListNode) -> ListNode:
        """
        Returns the middle node of a singly linked list.
        If there are two middle nodes, the second middle node is returned.
        """

        # Both slow and fast start at the head of the list
        slow = fast = head

        # Traverse until fast reaches the end (or one before end)
        while fast and fast.next:
            # Fast moves two nodes ahead each time
            fast = fast.next.next
            # Slow moves one node ahead each time
            slow = slow.next

        # When fast reaches the end, slow is at the middle
        return slow

