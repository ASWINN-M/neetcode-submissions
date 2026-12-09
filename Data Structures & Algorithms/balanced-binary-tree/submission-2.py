# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True
        balance = True
        def left_check(root):
            nonlocal balance

            if not root:
                return 0
            
            l = left_check(root.left)
            r = left_check(root.right)
            if abs(l - r) > 1:
                balance = False

            return 1 + max(r , l)
        def right_check(root):
            nonlocal balance

            if not root:
                return 0
            
            l = left_check(root.left)
            r = left_check(root.right)
            if abs(l - r) > 1:
                balance = False
            return 1 + max(l , r)
        lef = left_check(root.left)
        rig = right_check(root.right)
        return balance and abs(rig - lef) <= 1