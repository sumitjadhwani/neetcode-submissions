# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        len_list = 0
        curr = head

        while curr:
            len_list+=1
            curr= curr.next
        
        print(len_list)
        curr = head

        remove_n = len_list - n 

        if remove_n == 0:
            head = head.next
            return head

        while curr:
            if remove_n == 1:
                curr.next = curr.next.next
            curr = curr.next
            remove_n-=1

        return head