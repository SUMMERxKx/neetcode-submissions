# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        
        if not root:
            return []

        count = 0
        q = deque([(root, count)])
        
        res = []
        
        while q:
            node, count = q.popleft()
            
            if count == len(res):
                res.append([])

            res[count].append(node.val)
            count += 1
            
            if node.left:
                q.append((node.left, count))
            if node.right:
                q.append((node.right, count))
        
        return res

            
        
        