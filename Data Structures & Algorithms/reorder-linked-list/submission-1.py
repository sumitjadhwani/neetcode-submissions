# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        list_len = 0
        temp = head
        temp_list = head.next
        # print(temp_list.val)
        
        stack = []

        while temp:
            stack.append(temp.val)
            temp=temp.next
            list_len+=1
        print(list_len)
        list_len-=1
        
        for i in range(0,len(stack)//2,1):
            print(f'len: {list_len}')
            temp = ListNode()
            if(list_len == 0):
                break
            #add from stack
            temp.val = stack.pop()
            temp.next = None
            head.next = temp
            head = head.next
            list_len -=1

            #add from ll
            if(list_len == 0):
                break
            temp = ListNode()
            temp.val = temp_list.val
            temp.next = None
            head.next = temp
            head = head.next
            temp_list = temp_list.next
            list_len-=1
        



        