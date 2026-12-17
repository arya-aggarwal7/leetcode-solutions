class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution(object):
    def postorderTraversal(self, root):

        result = []

        def inorder(node):

            if node is None:
                return


            inorder(node.left)
            
            inorder(node.right)
            result.append(node.val)

        inorder(root)


        return result