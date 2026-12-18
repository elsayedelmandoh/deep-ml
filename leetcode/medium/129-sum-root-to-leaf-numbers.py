"""129. Sum Root to Leaf Numbers
LeetCode - Medium

You are given the root of a binary tree containing digits from 0 to 9 only.

Each root-to-leaf path in the tree represents a number.

For example, the root-to-leaf path 1 -> 2 -> 3 represents the number 123.
Return the total sum of all root-to-leaf numbers. Test cases are generated so that the answer will fit in a 32-bit integer.

A leaf node is a node with no children.

Example 1:

Input: root = [1,2,3]
Output: 25
Explanation:
The root-to-leaf path 1->2 represents the number 12.
The root-to-leaf path 1->3 represents the number 13.
Therefore, sum = 12 + 13 = 25.

Example 2:

Input: root = [4,9,0,5,1]
Output: 1026
Explanation:
The root-to-leaf path 4->9->5 represents the number 495.
The root-to-leaf path 4->9->1 represents the number 491.
The root-to-leaf path 4->0 represents the number 40.
Therefore, sum = 495 + 491 + 40 = 1026.

Constraints:

The number of nodes in the tree is in the range [1, 1000].
0 <= Node.val <= 9
The depth of the tree will not exceed 10.

To solve the "Sum Root to Leaf Numbers" problem, we can use a depth-first traversal approach to calculate the sum of root-to-leaf numbers.

1. **Understand the problem:**
   - We're given the root of a binary tree containing digits from 0 to 9 only.
   - Each root-to-leaf path in the tree represents a number.
   - We need to return the total sum of all root-to-leaf numbers.

2. **Approach:**
   - We can perform a depth-first traversal of the binary tree, keeping track of the current number formed from the root to the current node.
   - When we reach a leaf node, we add the number formed to the total sum.
   - We recursively traverse the left and right subtrees while updating the current number.

3. **Algorithm:**
   - Initialize a variable `total_sum` to store the total sum of root-to-leaf numbers, initially set to 0.
   - Define a recursive function `dfs(node, current_number)` to traverse the binary tree:
     - Base case: If the current node is None, return.
     - Update `current_number` by appending the value of the current node.
     - If the current node is a leaf node, add `current_number` to `total_sum`.
     - Recursively call `dfs` on the left and right subtrees with updated `current_number`.
   - Call the `dfs` function with the root node and an empty string as the initial `current_number`.
   - Return the `total_sum`.

4. **Code Implementation in Python:**

5. **Complexity Analysis:**
   - Time complexity: O(n) - We visit each node once during the depth-first traversal.
   - Space complexity: O(h) - The recursion depth can be at most the height of the binary tree.
"""
from typing import Optional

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
