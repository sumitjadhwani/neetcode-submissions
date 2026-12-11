# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def serialize(root, out):
            if not root:
                out.append('#')
                return
            
            out.append(f',{root.val}')
            serialize(root.left, out)
            serialize(root.right, out)
        
        root_str, subroot_str = [], []
        serialize(root, root_str)
        serialize(subRoot, subroot_str)

        return "".join(subroot_str) in "".join(root_str)