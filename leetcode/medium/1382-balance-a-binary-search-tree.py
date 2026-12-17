"""1382. Balance a Binary Search Tree
LeetCode - Medium

Given the root of a binary search tree, return a balanced binary search tree with the same node values. If there is more than one answer, return any of them.

A binary search tree is balanced if the depth of the two subtrees of every node never differs by more than 1.

Example 1:

Image: Q50-1382-Balance-a-Binary-Search-Tree.jpg

Input: root = [1,null,2,null,3,null,4,null,null]
Output: [2,1,3,null,null,null,4]
Explanation: This is not the only correct answer, [3,1,4,null,2] is also correct.

Example 2:

Image: Q50-1382-Balance-a-Binary-Search-Tree-2.jpg

Input: root = [2,1,3]
Output: [2,1,3]

Constraints:

The number of nodes in the tree is in the range [1, 104].
1 <= Node.val <= 105

1. **In-order Traversal**: Perform an in-order traversal of the BST to obtain a sorted list of node values. This step ensures that we have all the values in increasing order.

2. **Build Balanced BST**: Use the sorted list of node values to construct a balanced BST. We can do this by recursively selecting the middle element of the list as the root node, then constructing the left and right subtrees from the left and right halves of the list, respectively.

Explanation of the Code

1. **TreeNode Class**: This class defines the structure of a tree node.

2. **Solution Class**:
   - `balanceBST`: This method calls the `inorder_traversal` to get the sorted node values and then calls `build_balanced_bst` to construct the balanced BST.
   - `inorder_traversal`: This recursive method performs an in-order traversal of the BST and collects the node values in a list.
   - `build_balanced_bst`: This recursive method constructs a balanced BST from the sorted node values. It selects the middle element as the root, then recursively constructs the left and right subtrees from the left and right halves of the list, respectively.

3. **Example Usage**: The provided example constructs an imbalanced BST and then balances it using the `balanceBST` method.
"""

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
