class Node:
    def __init__(self,pid,pname,quant,price):
        self.pid=pid
        self.pname=pname
        self.quant=quant
        self.price=price
        self.next=None

class Market:
    def __init__(self):
        self.head=None

    def add(self,pid,pname,quant,price):
        new_node=Node(pid,pname,quant,price)
        if self.head is None:
            self.head=new_node
        else:
            temp=self.head
            while temp.next is not None:
                temp=temp.next
            temp.next=new_node

    def search(self,key):
        found=False
        if self.head is None:
            print("list is empty")
            return
        else:
            temp=self.head
            while temp is not None:
                if temp.pid==key:
                    found=True
                    break
                temp=temp.next
        if found:
            print("product is present")
        else:
            print("product is not present")

    def update(self,pid,quant):
        if self.head is None:
            print("list is empty")
            return
        temp=self.head
        while temp is not None:
            if temp.pid==pid:
                temp.quant=quant
                print("quantity updated")
                return
            temp=temp.next
        print("product not found")

    def delete(self,pid):
        prev_node=None
        temp=self.head
        if self.head is None:
            print("list is empty cant delete")
            return
        if self.head.pid==pid:
            self.head=self.head.next
            print("head deleted")
        
        while temp is not None:
            if temp.pid==pid:
                prev_node.next=temp.next
                return
            prev_node=temp
            temp=temp.next
        print("not a data")

    def display(self):
        if self.head is None:
            print("nothing to display")
        temp=self.head
        while temp is not None:
            print("\npid : ",temp.pid)
            print("pname: ",temp.pname)
            print("quantity: ",temp.quant)
            print("price: ",temp.price)
            print("-------------------------")
            temp=temp.next

    def max_min(self):
        max=self.head.price
        min=self.head.price
        temp=self.head
        if self.head is None:
            print("nothing to comapre")
            return
        while temp is not None:
            if temp.price>max:
                max=temp.price
            if temp.price<min:
                min=temp.price
            temp=temp.next
        print("maximum price : ",max)
        print("minimum price: ",min)

    def limit(self,limit):
        if self.head is None:
            print("nothing is here")
            return
        temp=self.head
        print("\nproduct under limit  ",limit," are: ")
        while temp is not None:
            if temp.quant<limit:
                print(temp.pname)
            temp=temp.next


p1=Market()
p1.add(1,"laptop",2,60000)
p1.add(2,"mouse",3,1000)
p1.add(3,"keypad",5,3000)
p1.search(2)
p1.update(5,4)
p1.delete(2)
p1.display()
p1.max_min()
p1.limit(3)

            