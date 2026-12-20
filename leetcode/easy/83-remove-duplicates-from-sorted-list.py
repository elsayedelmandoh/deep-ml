"""LeetCode 83: Remove Duplicates from Sorted List (Easy).

Given the head of a sorted singly linked list, delete duplicates so
each value appears only once and return the list.

Approach: walk the list once; whenever the next node repeats the
current value, unlink it, otherwise advance.
"""

from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def deleteDuplicates(
        self, head: Optional[ListNode]
    ) -> Optional[ListNode]:
        node = head
        while node is not None and node.next is not None:
            if node.next.val == node.val:
                node.next = node.next.next
            else:
                node = node.next
        return head
