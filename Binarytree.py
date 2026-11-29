class Node:
    def __init__(self,val):
        self.val=val
        self.left=None
        self.right=None

class BST:
    def __init__(self):
        self.root=None

    def insert(self,root,val):

        if root is None:
            return Node(val)

        if val<root.val:
            root.left=self.insert(root.left,val)

        elif val>root.val:
            root.right=self.insert(root.right,val)

        return root




b1=BST()
values=[45, 78, 32, 89, 56, 92, 67, 34, 85, 73, 61, 98]
for i in values:
   b1.root=b1.insert(b1.root,i)




        
