# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        d = 0
         
        def inorder(root):
            nonlocal d
            if not root:
                return 0
            

            l = inorder(root.left)
            r = inorder(root.right)
            d = max(d , l + r)
            return 1 + max(l , r)
        
        inorder(root)
        return d