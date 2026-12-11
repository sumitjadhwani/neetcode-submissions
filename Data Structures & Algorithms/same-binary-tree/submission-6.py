# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        
        stack = [(p,q)]

        while stack:
            p,q = stack.pop()

            #check none condition
            if not p and not q:
                continue
            
            # only one node is missing or val not same
            if not p or not q or p.val!=q.val:
                return False
            
            stack.append((p.right,q.right))
            stack.append((p.left,q.left))

        return True