"""112. Path Sum
LeetCode - Easy

Given the root of a binary tree and an integer targetSum, return true if the tree
has a root-to-leaf path such that adding up all the values along the path equals
targetSum. A leaf is a node with no children.

Approach: a depth-first walk that carries each root-to-leaf path along as a
string, then checks whether any of those paths adds up to targetSum. A path only
counts at a leaf, so a tree with no complete path returns false.
"""

# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def hasPathSum(self, root, targetSum):
        def dfs(node, path):
            if not node:
                return None

            path += str(node.val)

            if not node.left and not node.right:
                res.append(path)
            else:
                path += "->"
                dfs(node.left, path)
                dfs(node.right, path)

        res = []

        dfs(root, "")

        ans = [i.split("->") for i in res]

        return any(sum(map(int, i)) == targetSum for i in ans)
        