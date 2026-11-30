class Student:
    def __init__(self,marks):
        self.__marks=marks

    @property
    def marks(self):
        return self.__marks

    @marks.setter
    def marks(self,val):
        if val>0 and val<100:
            self.__marks=val
        else:
            print("invalid marks")

s1=Student(99)
print(s1.marks)
s1.marks=-1
print(s1.marks)

