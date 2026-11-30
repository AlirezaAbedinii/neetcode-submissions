# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        def max_dist(node):
            
            left = 0
            right = 0
            if node.left:
                l_result = max_dist(node.left)
                left = max(l_result) + 1
            if node.right:
                r_result = max_dist(node.right)
                right = max(r_result) + 1
            global best
            self.best  = max(self.best, left + right)
            return [left, right]


        
        self.best = 0
        result = max_dist(root)
        return self.best