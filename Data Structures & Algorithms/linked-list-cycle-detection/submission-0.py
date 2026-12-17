# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = fast = head               # 같은 곳에서 출발

        while fast and fast.next:        # fast가 2칸 갈 수 있는 동안
            slow = slow.next             # 1칸
            fast = fast.next.next        # 2칸

            if slow is fast:             # 만났다
                return True

        return False                     # fast가 끝에 닿았다