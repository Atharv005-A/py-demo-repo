class Node:
    def __init__(self,value):
        self.data=value
        self.next=None

class SLL:
    def __init__(self):
        self.head=None

    def append(self,val):
        new_node=Node(val)
        if self.head==None:
            self.head=new_node
        else:
            temp=self.head
            while temp.next is not None:
                temp=temp.next
            temp.next=new_node

    def traversl(self):
        if self.head==None:
            print("sll is empty")
        else:
            temp=self.head
            while temp is not None:
                print(temp.data,end="->")
                temp=temp.next
            print("none")

list1=SLL()

list1.append(40)
list1.append(50)
list1.traversl()