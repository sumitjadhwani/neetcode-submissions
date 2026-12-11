# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

#iterative DFS
# for diameter or balanced we need to process first the child node so approach will be bottom-up i.e postorder
class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True

        heights = {None: 0}
        stack = [(root, False)]

        while stack:
            node, visited = stack.pop()
            
            # if not node:
            #     continue

            if visited:
                left_height = heights[node.left]
                right_height = heights[node.right]

                if abs(left_height - right_height) > 1:
                    return False
                heights[node] = 1 + max(left_height, right_height)

            else:
                stack.append((node, True))
                if node.right: stack.append((node.right, False))
                if node.left: stack.append((node.left, False))

        return True
