#BST using Linked List
class Node:
    def __init__(self, value):
        self.left=None
        self.data=value
        self.right=None
_DEFAULT = object()

class BST:
    def __init__(self):
        self.root=None
        self.cnt=0
       
    def insert(self, new_node):
        self.cnt += 1
        if self.root is None: ##BST is empty
            self.root=new_node
        else:
            temp=self.root
            while True:
                if new_node.data<temp.data: #left subtree
                    if temp.left is None:
                        temp.left=new_node
                        return
                    else:
                        temp=temp.left
                else: #right subree
                    if temp.right is None:
                        temp.right=new_node
                        return
                    else:
                        temp=temp.right
    def inorder(self, rt):
        if rt is None:
            return
        else:
            self.inorder(rt.left)
            print(rt.data, end=" ")
            self.inorder(rt.right)
    def preorder(self, rt):
        if rt is None:
            return
        else:
            print(rt.data, end=" ")
            self.preorder(rt.left)
            self.preorder(rt.right)
    def postorder(self, rt):
        if rt is None:
            return
        else:
            self.postorder(rt.left)
            self.postorder(rt.right)
            print(rt.data, end=" ")
    def findminmax(self):
        temp=self.root
        while temp.left:
            temp=temp.left
        print("\nMin: ", temp.data)
        temp=self.root
        while temp.right:
            temp=temp.right
        print("\nMax: ", temp.data)

    def search(self, key, key2=None):
        if key2 is not None:
            target = key2
            temp = key
        else:
            target = key
            temp = self.root

        while temp is not None:
            if temp.data == target:
                print(f"\n{target} found in BST")
                return temp
            elif target < temp.data:
                temp = temp.left
            else:
                temp = temp.right
        print(f"\n{target} not found in BST")
        return None

    def level_order(self, rt=None):
        if rt is None:
            rt = self.root
        if rt is None:
            return
        queue = [rt]
        while queue:
            curr = queue.pop(0)
            print(curr.data, end=" ")
            if curr.left:
                queue.append(curr.left)
            if curr.right:
                queue.append(curr.right)

    levelorder = level_order

    def count_nodes(self, rt=_DEFAULT):
        if rt is _DEFAULT:
            rt = self.root
        if rt is None:
            return 0
        return 1 + self.count_nodes(rt.left) + self.count_nodes(rt.right)

    count = count_nodes

b1=BST()
b1.insert(Node(100))
b1.insert(Node(10))
b1.insert(Node(450))
b1.insert(Node(0))
b1.insert(Node(65))
b1.insert(Node(300))
print("\nInorder: ")
b1.inorder(b1.root)
print("\nNo of nodes: ", b1.count(b1.root))
print("\nPreorder: ")
b1.preorder(b1.root)
print("\nPostorder: ")
b1.postorder(b1.root)
b1.findminmax()
print("\nLevel Order: ")
b1.level_order(b1.root)
b1.search(65)
b1.search(999)
