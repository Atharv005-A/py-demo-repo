import datetime
class Emp:
    def __init__(self,id,name,bsal):
        if not isinstance(id,int):
            raise ValueError("enter numeric id")
        self.id=id
        self.name=name
        self.bsal=bsal
        self.__sal=0
        self.cdate=datetime.datetime.now()

            

    def display(self):
        print("empid: ",self.id)
        print("emp_name: ",self.name)
        print("basic_sal: ",self.bsal)
        

    def get_sal(self):
        return self.__sal

    def set_sal(self,val):
        try:
            if not isinstance(val,int):
                raise TypeError("cant accept non numeric sal ")
            if val<0:
                raise ValueError("salary cant be negative!!")
            
            if val>0:
                self.__sal=val
            else:
                print("cant accept salary less than zero or zero")
        except ValueError as e:
            print(e)
        except TypeError as t:
            print(t)

    def cal_sal(self):
        hra=self.bsal%20
        da=self.bsal%10
        pf=self.bsal%12
        netsal=self.bsal+hra+da-pf
        print("total salary: ",netsal)

class Dep:
    def __init__(self,did,dname):
        self.did=did
        self.dname=dname
        self.emps=[]

    def add_emp(self,emp):
        self.emps.append(emp)
        print("emp added")

    def rem_emp(self,emp):
        self.emps.remove(emp)
        print("emp removed")

    def display_emp(self):
        print("did: ",self.did)
        print("dname: ",self.dname)
        for i in self.emps:
            i.display()
            print("----------------")



try:
    e1=Emp(1,"Atharv",5000)
    e1.display()
    e1.set_sal('a')
    print("sal: ",e1.get_sal())
    e1.cal_sal()

    e2=Emp(2,"abhi",55000)
    e2.set_sal(60000)

    d1=Dep(1,"it")
    d1.add_emp(e1)
    d1.add_emp(e2)
    d1.rem_emp(e2)
    d1.display_emp()
except ValueError as e:
    print(e)

