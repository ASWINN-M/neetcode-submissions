# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        depth = 0

        if not root:
            return depth
        
        def inorder(root , depth):
            if not root:
                return 0
            
            
            depth = max(depth , inorder(root.left , depth) + 1, inorder(root.right , depth) + 1)

            return depth
        return inorder(root , 0) 
        