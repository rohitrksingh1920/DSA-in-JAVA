# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        if not head or not head.next or k == 0:
            return head

        curr = head
        n = 1

        while curr.next:
            curr = curr.next
            n += 1

        k %= n
        if k == 0:
            return head

        curr.next = head

        for _ in range(n - k):
            curr = curr.next

        new_head = curr.next
        curr.next = None

        return new_head
