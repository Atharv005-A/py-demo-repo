class Node:
    def __init__(self,pid,pname,quant,price):
        self.pid=pid
        self.pname=pname
        self.quant=quant
        self.price=price
        self.prev=None
        self.next=None

class DLL:
    def __init__(self):
        self.head=None

    def add(self,pid,pname,quant,price):
        new=Node(pid,pname,quant,price)
        if self.head is None:
            self.head=new
            return
        temp=self.head
        while temp.next is not None:
            temp=temp.next
        temp.next=new
        new.prev=temp

    def search(self,key):
        f=False
        if self.head is None:
            return
        temp=self.head
        while temp is not None:
            if temp.pid==key:
                f=True
                return
            temp=temp.next
        if f:
            print("is present")
        else:
            print("not present")

    def update(self,pid,quant):
        if self.head is None:
            return
        temp=self.head
        while temp is not None:
            if temp.pid==pid:
                temp.quant=quant
                print("updated")
                return
            temp=temp.next
        print("not present")

    def delete(self,pid):
        if self.head is None:
            print("nothing to delete")
            return
        temp=self.head
        while temp is not None:
            if temp.pid==pid:
                if temp.prev is None:
                    self.head=temp.next
                else:
                    temp.prev.next=temp.next
                if temp.next is not None:
                    temp.next.prev=temp.prev
                print("deleted")
                return
            temp=temp.next
        print("not found")

    def display(self):
        if self.head is None:
            print("nothing to display")
            return
        temp=self.head

        while temp is not None:
            print(temp.pid,end="->")
            temp=temp.next
        print("None")

    def min_max(self):
        if self.head is None:
            print("nothing to compare")
            return
        min=self.head.price
        max=self.head.price
        temp=self.head
        while temp is not None:
            if temp.price>max:
                max=temp.price
            if temp.price<min:
                min=temp.price
            temp=temp.next
        print("max: ",max)
        print("min: ",min)

    def reverse(self):
        temp=self.head
        while temp is not None:
            temp.prev,temp.next=temp.next,temp.prev

            if temp.prev is None:
                self.head=temp

            temp=temp.prev

    

p=DLL()
p.add(1,"a",2,3000)
p.add(2,"b",3,3000)
p.add(3,"c",4,4000)
p.search(0)
p.update(2,5)
p.delete(0)
p.display()
p.min_max()
p.reverse()
p.display()
