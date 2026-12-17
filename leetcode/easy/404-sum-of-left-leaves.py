"""404. Sum of Left Leaves
LeetCode - Easy

Given the root of a binary tree, return the sum of all left leaves.

A leaf is a node with no children. A left leaf is a leaf that is the left child of another node.

Example 1:

Input: root = [3,9,20,null,null,15,7]
Output: 24
Explanation: There are two left leaves in the binary tree, with values 9 and 15 respectively.
Example 2:

Input: root = [1]
Output: 0

Constraints:

The number of nodes in the tree is in the range [1, 1000].
-1000 <= Node.val <= 1000

1. **Understand the problem:**
   - We're given the root of a binary tree.
   - We need to find and return the sum of all left leaves in the binary tree.
   - A left leaf is a leaf node that is the left child of its parent.

2. **Approach:**
   - We can perform a depth-first traversal of the binary tree, keeping track of whether each node is a left child.
   - If a node is a leaf node and a left child, we add its value to the sum.
   - Otherwise, we recursively traverse its left and right subtrees.

3. **Algorithm:**
   - Initialize a variable `total_sum` to store the sum of left leaves, initially set to 0.
   - Define a recursive function `dfs(node, is_left)` to traverse the binary tree:
     - Base case: If the current node is None, return.
     - If the current node is a leaf node and a left child (`is_left` is True), add its value to `total_sum`.
     - Recursively call `dfs` on the left and right subtrees with updated `is_left` values.
   - Call the `dfs` function with the root node and False (since the root is not a left child).
   - Return the `total_sum`.

5. **Complexity Analysis:**
   - Time complexity: O(n) - We visit each node once during the depth-first traversal.
   - Space complexity: O(h) - The recursion depth can be at most the height of the binary tree.
"""

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def sumOfLeftLeaves(self, root: TreeNode) -> int:
        def dfs(node, is_left):
            if not node:
                return 0
            if not node.left and not node.right and is_left:
                return node.val
            return dfs(node.left, True) + dfs(node.right, False)
        
        return dfs(root, False)

# Example usage:
# Construct the binary tree
root = TreeNode(3)
root.left = TreeNode(9)
root.right = TreeNode(20)
root.right.left = TreeNode(15)
root.right.right = TreeNode(7)

# Create an instance of the Solution class
solution = Solution()

# Calculate the sum of left leaves
# print(solution.sumOfLeftLeaves(root))  # Output: 24
