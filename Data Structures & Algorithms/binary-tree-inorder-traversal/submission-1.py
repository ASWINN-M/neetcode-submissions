# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        res = []
        if not root:
            return res
        def root_trav(root , res):
            if not root:
                return
            
            root_trav(root.left , res)
            res.append(root.val)
            root_trav(root.right , res)
        
        root_trav(root , res)
        return res

