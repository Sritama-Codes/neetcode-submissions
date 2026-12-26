# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node,maxsof):
            if node is None:
                return 0
            c=0
            if node.val>=maxsof:
                c=1
                maxsof=node.val
            c+=dfs(node.left,maxsof)
            c+=dfs(node.right,maxsof)
            return c
        return dfs(root,root.val)