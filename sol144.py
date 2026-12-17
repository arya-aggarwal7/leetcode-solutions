class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution(object):
    def preorderTraversal(self, root):

        result = []

        def inorder(node):

            if node is None:
                return

            result.append(node.val)
            inorder(node.left)
            
            inorder(node.right)

        inorder(root)


        return result