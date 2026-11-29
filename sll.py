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

    def insert_at(self,val,pos):
        new_node=Node(val)
        if pos==0:
            new_node.next=self.head
            self.head=new_node
        else:
            temp=self.head
            prev_node=None
            count=0
            while temp is not None and count<pos:
                prev_node=temp
                temp=temp.next
                count+=1
            prev_node.next=new_node
            new_node.next=temp

    def delete(self,val):
        temp=self.head
        if temp.next is not None:
            if temp.data==val:
                self.head=temp.next
                del temp
            else:
                found=False
                prev_node=None
                while temp is not None: 
                    if temp.data==val:
                        found=True
                        break
                    prev_node=temp
                    temp=temp.next

                if found:
                    prev_node.next=temp.next
                    return
                else:
                    print("node not found")

    def delete(self,val):
        temp=self.head
        if temp
            

list1=SLL()
list1.append(10)
list1.append(20)
list1.append(30)
list1.append(40)
list1.append(50)

list1.traversl()
list1.insert_at(35,3)
list1.traversl()

list1.delete(10)
list1.traversl()