# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:

        # dynamic programming? 
        # max result of a node assuming it's the root. 
        # any minimum numbers reject? no 
        # add right and left subtrees + root node value. 
        #  Add only if not negative? or the minimum between 0 and the value? need to account for all negative trees. 
        # start at the leaf nodes and work way up? 
        # post-order traversal. 

        res = float('-inf')
        

        def post_order(node): 
            nonlocal res
            if not node: 
                return 0

            left_result = post_order(node.left)
            
            right_result = post_order(node.right)

            path = node.val + max(0, left_result) + max(0, right_result)
            
            res = max(res, path) 
            return node.val + max(0, left_result, right_result)
        
        post_order(root)
        return res


            
            
            

        
