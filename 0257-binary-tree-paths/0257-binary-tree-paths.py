# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def paths(self, root: Optional[TreeNode], s: str) -> List[str]:
        s += ("" if s == "" else "->") + str(root.val)
        if root.left:
            self.paths(root.left, s)
        if root.right:
            self.paths(root.right, s)
        if root.left is None and root.right is None:
            self.z.append(s)
        return self.z

    def binaryTreePaths(self, root: Optional[TreeNode]) -> List[str]:
        self.z = []
        return self.paths(root, "")