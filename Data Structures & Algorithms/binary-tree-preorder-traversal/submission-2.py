# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        res = []
        if not root:
            return []
        def pre(root , res):
            if not root:
                return 
            
            res.append(root.val)
            pre(root.left , res)
            pre(root.right , res)
        
        pre(root , res)
        return res