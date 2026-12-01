class Student:
    def __init__(self,a):
        self.a=a

    def __add__(self,other):
        return self.a+other.a
    
    def __sub__(self,other):
        return self.a-other.a

    def __mul__(self,other):
        return self.a*other.a

    def __truediv__(self,other):
        return self.a/other.a

    def __gt__(self,other):
        return self.a>other.a

    def __lt__(self,other):
        return self.a<other.a

    def __nq__(self,other):
        return self.a!=other.a

s1=Student(int(input("a:")))
s2=Student(int(input("a")))
print("adding obj:",s1+s2)
print("subtract: ",s1-s2)
print("multiplication :",s1*s2)
print("div: ",s1/s2)
print("is s1 greter than s2: ",s1>s2)
print("is s1 less than s2: ",s1<s2)
print("is not eual: ",s1!=s2)
