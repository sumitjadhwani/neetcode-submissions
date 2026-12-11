# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

#iterative dfs- postorder(bottom up)
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        
        if not root:
            return 0

        height = {None:0}
        stack = [(root,False)]
        diameter = 0
        while stack:
            node, visited = stack.pop()

            if visited:
                lh = height[node.left]
                rh = height[node.right]
                diameter = max(diameter, lh+rh)

                height[node] = 1 + max(lh, rh)
                
            else:
                stack.append((node, True))
                if node.right: stack.append((node.right, False))
                if node.left: stack.append((node.left, False))

        return diameter
