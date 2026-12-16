# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def bstToGst(self, root: TreeNode) -> TreeNode:
        self.running_sum = 0
        self.reverse_inorder_traversal(root)
        return root
    
    def reverse_inorder_traversal(self, node: TreeNode):
        if not node:
            return
        
        if node.right:
            self.reverse_inorder_traversal(node.right)
        
        self.running_sum += node.val
        node.val = self.running_sum
        
        if node.left:
            self.reverse_inorder_traversal(node.left)
