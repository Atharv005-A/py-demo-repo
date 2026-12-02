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

        else:
            return self.search(root.right,key)

    
    def inorder(self,root):
        if root is None:
            return
        self.inorder(root.left)
        print(root.val,end=" ")
        self.inorder(root.right)

    def preorder(self,root):
        if root is None:
            return
        print(root.val,end=" ")
        self.preorder(root.left)
        self.preorder(root.right)


    def postorder(self,root):
        if root is None:
            return
        self.postorder(root.left)
        self.postorder(root.right)
        print(root.val,end=" ")


   
    def min(self,root):
        if root is None:
            return
        while root.left is not None:
            root=root.left
        return root.val

    def max(self,root):
        if root is None:
            return
        while root.right is not None:
            root=root.right
        return root.val


    def count(self,root,key):
        if root is None:
            return 0

        if root.val>key:
            return 1+ self.count(root.left,key)+self.count(root.right,key)
        else:
            return self.count(root.right,key)
    

    


b=BST()
value=[45, 78, 32, 89, 56, 92, 67, 34, 85, 73, 61, 98]
for i in value:
    b.root=b.insert(b.root,i)

print(b.search(b.root,100))
print("\n")
b.inorder(b.root)
print("\n")
b.preorder(b.root)
print("\n")
b.postorder(b.root)
print("\n")
print(b.min(b.root))
print("\n")
print(b.max(b.root))
print("\n")
print(b.count(b.root,50))


