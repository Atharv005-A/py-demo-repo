class Emp:
    def __init__(self,name,sal):
        self.name=name
        self.sal=sal

    def display(self):
        print("name : ",self.name)
        print("salary: ",self.sal)

class Man(Emp):
    def __init__(self,name,sal,dep):
        super().__init__(name,sal)
        self.dep=dep

    def display(self):
        super().display()
        print("department : ",self.dep)

m=Man("abhi",50000,"it")
m.display()