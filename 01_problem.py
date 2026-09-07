<<<<<<< HEAD
class TwoDVector:
    def __init__(self,i,j):
        self.i=i
        self.j=j

    def show(self):
        print(f"The vector is {self.i}i+{self.j}j")


class ThreeDVector(TwoDVector):
    def __init__(self,i,j,k):
        super().__init__(i,j)
        self.k=k

    def show(self):
        print(f"The vector is {self.i}i+{self.j}j+{self.k}k")   


a=TwoDVector(1,2)
a.show()
b=ThreeDVector(1,2,3)
b.show()
        

=======
class programmer:
    company="microsoft"
    
    def __init__(self,name,salary,pincode):

        self.name=name
        self.salary=salary
        self.pincode=pincode
        



p=programmer("harry",1200000,23747)

print(p.name,p.salary,p.pincode,p.company)  
r=programmer("Aman",1200000,23747)     
print(r.name,r.salary,r.pincode,r.company)    
>>>>>>> ba094f4a08dfba3bdcb53ba807ddb4e4172c4b8e
