# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def balanceBST(self, root: TreeNode) -> TreeNode:
        # Step 1: Perform in-order traversal to get sorted node values
        values = []
        self.inorder_traversal(root, values)
        
        # Step 2: Build a balanced BST from the sorted values
        return self.build_balanced_bst(values, 0, len(values) - 1)
    
    def inorder_traversal(self, node: TreeNode, values: list):
        if not node:
            return
        self.inorder_traversal(node.left, values)
        values.append(node.val)
        self.inorder_traversal(node.right, values)
    
    def build_balanced_bst(self, values: list, start: int, end: int) -> TreeNode:
        if start > end:
            return None
        mid = (start + end) // 2
        root = TreeNode(values[mid])
        root.left = self.build_balanced_bst(values, start, mid - 1)
        root.right = self.build_balanced_bst(values, mid + 1, end)
        return root