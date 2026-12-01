class engine:
    def start(self):
        print("enegine started")

class car:
    def __init__(self):
        self.engine=engine()

    def start(self):
        self.engine.start()
        print("car started")

c=car()
c.start()
