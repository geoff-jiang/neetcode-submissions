# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # how do pre order and in order relate
        # preorder traversal has root node first
        # find root node in inorder traversal -> split into left and right halfs.
        # the pre order traversal always has the root ndoe next -> need a pointer to keep track? 
        # repeatedly split left and right halves. recursion? 
        # root.right = buildtree(index of preorder, inorder list?)
        # this function will keep splitting (finding the indx of the root) then incrementing the index. 
        # hashmap for inorder index and values? 
        inorder_dict = {}
        for i, v in enumerate(inorder):
            inorder_dict[v] = i
        self.pre_idx = 0
        def build_sub_tree(l, r): 
            if l > r:
                return None
            root_val = preorder[self.pre_idx]
            self.pre_idx += 1
            root = TreeNode(val = root_val)
            mid = inorder_dict[root_val]
            root.left = build_sub_tree(l, mid - 1)
            root.right = build_sub_tree(mid + 1, r)
            return root
        
        return build_sub_tree(0, len(inorder) - 1)


