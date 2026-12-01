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

    def search(self,root,key):
        if root  is None:
            return False

        if root.val==key:
            return True

        if key<root.val:
            return self.search(root.left,key)
        else:
            return self.search(root.right,key)

b=BST()
value=[10,20,30,40,50]
for i in value:
    b.root=b.insert(b.root,i)
print(b.search(b.root,110))

