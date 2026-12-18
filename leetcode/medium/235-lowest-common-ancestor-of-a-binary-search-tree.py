"""235. Lowest Common Ancestor of a Binary Search Tree
LeetCode - Medium

Given a binary search tree and two of its nodes, return their lowest common
ancestor, the deepest node that has both of them as descendants.

Approach: walk down from the root. While both nodes are smaller than the current
one, go left; while both are larger, go right. The first node that sits between
them, or equals one of them, is the answer.
"""

class Solution(object):
    def lowestCommonAncestor(self, root, p, q):
        """
        :type root: TreeNode
        :type p: TreeNode
        :type q: TreeNode
        :rtype: TreeNode
        """        
        # found what we want or there is nothing 
        if (root == p or root == q or not root): return root 
        
        #recursion
        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q) 
        
        if left and right: return root    # found common ancestor 
        elif left: return left
        elif right: return right
        