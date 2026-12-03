class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head or not head.next:
            return

        # 1. Push all node references onto the stack
        stack = []
        curr = head
        while curr:
            stack.append(curr)
            curr = curr.next

        # 2. Relink nodes in-place from both ends
        curr = head
        for _ in range(len(stack) // 2):
            tail = stack.pop()
            nxt = curr.next

            curr.next = tail
            tail.next = nxt
            curr = nxt

        # 3. Terminate the list to prevent a cycle
        curr.next = None