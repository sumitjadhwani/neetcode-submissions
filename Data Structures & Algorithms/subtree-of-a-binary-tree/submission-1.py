# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        self.subtree = False
        def sameTree(root1, root2):
            #check if two tress are similar
            if not root1 and not root2:
                return True
            if not root1 or not root2 or root1.val!=root2.val:
                return False
            
            return (sameTree(root1.left,root2.left) and sameTree(root1.right,root2.right))

        def dfs(root):
          if not root:
            return

          res = sameTree(root, subRoot)
          if res: 
            self.subtree = True
          if root.left:
            dfs(root.left)
          if root.right:
            dfs(root.right)
            
        dfs(root)
        return self.subtree
        