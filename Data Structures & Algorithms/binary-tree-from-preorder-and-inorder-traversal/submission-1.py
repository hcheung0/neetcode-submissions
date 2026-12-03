# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:

        d = {}
        for i in range(len(inorder)):
            d[inorder[i]] = i

        pre_idx = 0

        def build(lo, hi):
            nonlocal pre_idx

            if lo > hi:
                return None

            root = preorder[pre_idx]
            pre_idx += 1
            mid = d[root]

            rootNode = TreeNode(root)
            rootNode.left = build(lo, mid - 1)
            rootNode.right = build(mid + 1, hi)
            return rootNode

        return build(0, len(inorder) - 1)


        