# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        
        currp, currq = p, q
        stackp = []
        stackq = []

        while currp or currq or stackp or stackq:  
            if currq and currp:  
                if currp.val != currq.val:
                    return False
                else:
                    stackp.append(currp.right)
                    stackq.append(currq.right)
                    currp = currp.left
                    currq = currq.left
            elif currq or currp:
                return False
            else:
                currp = stackp.pop()
                currq = stackq.pop()
        return True
            
                    
                
