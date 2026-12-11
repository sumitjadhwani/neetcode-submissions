# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        
        if not p and not q:
            return True
        self.same = True

        def dfs(p,q):
            #process node
            if (not p and q) or  (not q and p):
                self.same = False
                return 
            elif (p.left and not q.left) or (q.left and not p.left):
                self.same = False
            
            elif (p.right and not q.right) or (q.right and not p.right):
                self.same = False
            
            elif p.val != q.val:
                self.same = False
                
            # if self.same == False:
            #     continue
            
            if p.left and q.left:
                dfs(p.left,q.left)
            if p.right and q.right:
                dfs(p.right, q.right)

        dfs(p,q)
        return self.same
