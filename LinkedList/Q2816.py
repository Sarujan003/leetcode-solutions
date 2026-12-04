# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def doubleIt(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # reverse
        prev = None
        curr = head

        while curr:
            tmp = curr.next
            curr.next = prev
            prev = curr
            curr = tmp

        curr = prev

        carry = 0

        while curr:
            num = curr.val * 2 + carry

            if num > 9:
                num = num - 10
                carry = 1

            else:
                carry = 0

            curr.val = num

            if not curr.next:
                break

            curr = curr.next

        if carry == 1:
            curr.next = ListNode(1,None)

        # reverse
        curr = prev
        prev = None

        while curr:
            tmp = curr.next
            curr.next = prev
            prev = curr
            curr = tmp

        return prev
