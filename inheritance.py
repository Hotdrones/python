class rectangle:
    def getdata(self):
        self.l=int(input("enter length:"))
        self.b=int(input("enter breath:"))

class area(rectangle):
    def clac(self):
        self.a=self.l*self.b
    def display(self):
        print(self.a)


A=area()
A.getdata()
A.clac()
A.display()