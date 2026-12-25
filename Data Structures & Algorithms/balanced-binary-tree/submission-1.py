class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        def checkh(node):
            if node is None:
                return 0

            left = checkh(node.left)
            if left == -1:
                return -1

            right = checkh(node.right)
            if right == -1:
                return -1

            if abs(left - right) > 1:
                return -1

            return 1 + max(left, right)

        return checkh(root) != -1