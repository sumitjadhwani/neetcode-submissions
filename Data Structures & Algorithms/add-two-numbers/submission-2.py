# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        num1=''
        num2=''

        while l1:
            num1+=str(l1.val)
            l1 = l1.next
        while l2:
            num2+=str(l2.val)
            l2 = l2.next
        # print(f'num1: {int(num1)} and num2: {int(num2)}')

        num1 = num1[::-1]
        num2 = num2[::-1]

        res = int(num1) + int(num2)

        if res == 0:
            return ListNode(0)
            
        l3 = ListNode()
        head = l3
        
        while res > 0:
            temp = ListNode()
            temp.val = res%10
            temp.next = None

            l3.next = temp
            l3 = l3.next

            res = res//10
        
        if res>0:
            temp = ListNode()
            temp.val = res
            temp.next = None
            l3.next = temp

        return head.next
        
            