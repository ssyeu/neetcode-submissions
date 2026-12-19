# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        
        curr, stack = root, []
        ns = []
        n = 0
        res = [0]

        while curr or stack:
            res.append(n)
            if curr:
                n += 1
                stack.append(curr.right)
                curr = curr.left
                ns.append(n)
            else:
                curr = stack.pop()
                n = ns.pop()

        return max(res)
            