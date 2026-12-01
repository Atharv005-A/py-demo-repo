class product:
    def __init__(self,name):
        self.name=name

    def display(self):
        print("name: ",self.name)


class cart:
    def __init__(self,pid,emp):
        self.pid=pid
        self.emp=emp

    def display(self):
        print("pid: ",self.pid)
        self.emp.display()

p=product("laptop")
c=cart(1,p)
c.display()