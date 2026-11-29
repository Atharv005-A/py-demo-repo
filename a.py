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

        if root is None:
            return False

        if root.val==key:
            return True

        if key<root.val:
            return self.search(root.left,key)

        if key>root.val:
            return self.search(root.right,key)

    def inorder(self,root):
        if root is not None:
            self.inorder(root.left)
            print(root.val,end=" ")
            self.inorder(root.right)


    def preorder(self,root):
        
        if root is not None:
            print(root.val,end=" ")
            self.preorder(root.left)
            self.preorder(root.right)

    def postorder(self,root):
        if root is not None:
            print(root.val,end=" ")
            self.postorder(root.right)
            self.postorder(root.left)

    def min(self,root):
        if root is None:
            return None

        while root.left is not None:
            root=root.left

        return root.val


    def max(self,root):
        if root is None:
            return None

        while root.right is not None:
            root=root.right

        return root.val



b1=BST()
values=[45, 78, 32, 89, 56, 92, 67, 34, 85, 73, 61, 98]
for i in values:
    b1.root=b1.insert(b1.root,i)

print(b1.search(b1.root,0))
b1.inorder(b1.root)
print("\n")
b1.preorder(b1.root)
print("\n")
b1.postorder(b1.root)

print("\nmin:")
print(b1.min(b1.root))

print("\nmax:")
print(b1.max(b1.root))
