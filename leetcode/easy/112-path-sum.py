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
        