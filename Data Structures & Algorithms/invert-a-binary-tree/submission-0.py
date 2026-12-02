# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        

        def trav(root , inv_tree):
            if not root:
                return
            
            inv_tree = TreeNode(root.val)
            inv_tree.left = trav(root.right , inv_tree)
            inv_tree.right = trav(root.left , inv_tree)

            return inv_tree
        
        return trav(root , TreeNode()) 
        