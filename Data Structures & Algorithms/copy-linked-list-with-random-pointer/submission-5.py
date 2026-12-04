"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        mapping = {}
        curr = head

        if head is None:
            return None
        while curr:
            # print(f'-->{curr.val,curr.next,curr.random}')
            mapping[curr] = Node(curr.val)
            curr = curr.next
        
        for main, copy in mapping.items():
            copy.next = mapping.get(main.next)
            copy.random = mapping.get(main.random)
        
        return mapping[head]
        