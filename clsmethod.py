class Product:
    count=0

    def __init__(self,name):
        self.name=name
        Product.count += 1

    @classmethod
    def counts(cls):
        print(cls.count)

p1=Product("laptop")
p2=Product("mouse")
p3=Product("keypad")

Product.counts()