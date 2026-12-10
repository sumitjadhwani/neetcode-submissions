# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

#recursive dfs O(n) space and time complexity
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        
        def dfs(node):
            left_depth = right_depth = 0
            if not node:
                return 0

            if node.left:
                left_depth = dfs(node.left)
            if node.right:
                right_depth = dfs(node.right)
            
            return 1 + max(left_depth, right_depth)

        return(dfs(root))