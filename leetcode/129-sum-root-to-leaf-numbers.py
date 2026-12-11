# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.ri0ght = right

class Solution:
    def sumNumbers(self, root: Optional[TreeNode]) -> int:
        def dfs(node, current_number):
            if not node:
                return
            current_number += str(node.val)
            if not node.left and not node.right:
                nonlocal total_sum
                total_sum += int(current_number)
                return
            dfs(node.left, current_number)
            dfs(node.right, current_number)
        
        total_sum = 0
        dfs(root, "")
        return total_sum