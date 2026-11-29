class Node:
    def __init__(self,pid,pname,quant,price):
        self.pid=pid 
        self.pname=pname
        self.quant=quant
        self.price=price
        self.next=None

class sll:
    def __init__(self):
        self.head=None

    def append(self,pid,pname,quant,price):
        new_node=Node(pid,pname,quant,price)
        if self.head==None:
            self.head=new_node
        else:
            temp=self.head
            while temp.next is not None:
                temp=temp.next
            temp.next=new_node

    def search(self,pid):
        found=False
        if self.head is None:
            print("list is empty")
            return
        temp=self.head
        while temp is not None:
            if temp.pid==pid:
                found=True
                print("product found")
                break
            temp=temp.next
        if found==False:
            print("product not found")

    def update(self,pid,quant):
        if self.head is None:
            print("there is no products at all")
            return
        temp=self.head
        while temp is not None:
            if temp.pid==pid:
                temp.quant=quant
                print("pid:",temp.pid)
                print("pname:",temp.pname)
                print("quanity:",temp.quant)
                break
            temp=temp.next

    def delete(self,pid):
        if self.head is None:
            print("there is no product")
            return
        temp=self.head
        if temp.pid==pid:
            self.head=temp.next
            return
        else:
            found=False
            prev_node=None
            while temp is not None:
                if temp.pid==pid:
                    found=True
                    break
                prev_node=temp
                temp=temp.next

            if found:
                prev_node.next=temp.next
                return
            else:
                print("product not found")

    def display(self):
        if self.head is None:
            print("there is no product")
            return
        temp=self.head
        while temp is not None:
            print("\n\n pid:",temp.pid,"\n pname:",temp.pname,"\n quantity:",temp.quant,"\nprice:",temp.price)
            temp=temp.next

    def highest(self):
        max=0
        max_prod=None
        temp=self.head
        if temp is None:
            print("there is no product")
            return
        while temp is not None:
            if temp.price>max:
                max=temp.price
                max_prod=temp.pname
            temp=temp.next
        print("prodcut with maxmimum price is :",max_prod," and its price is :",max)

    def limit(self,limit):
        temp=self.head
        if temp is None:
            print("there is no product")
            return
        print(f"product whose quantity is less than {limit}: ")
        while temp is not None:
            if temp.quant<limit:
                print(f"\npname:{temp.pname} and quantity:{temp.quant}")
            temp=temp.next




p1=sll()
p1.append(1,"laptop",1,60000)
p1.append(2,"mouse",2,100000)
p1.append(3,"keypad",3,5000)
p1.display()
p1.search(0)
p1.update(3,1)
p1.delete(0)
p1.display()
p1.highest()
p1.limit(2)