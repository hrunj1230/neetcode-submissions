# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        curr = head

        while curr:
            nxt = curr.next #nxt = 1
            curr.next = prev # 0.next = none
            prev = curr #prev = 0
            curr = nxt #curr = 1

        #nxt = 2
        # 1.next = 0
        #prev = 1
        #curr = 2

        #nxt = none
        #3.next = 2
        #prev = 3
        #curr = none
        return prev