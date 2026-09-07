<<<<<<< HEAD
class Animals:
    pass

class Pets(Animals):
    pass

class Dog(Pets):

    @staticmethod
    def bark():
        print("Bow Bow!")


d=Dog()

d.bark()
=======
class Calculator:
    def __init__(self,n):
        self.n = n

    def square(self):
        print(f"The square is {self.n*self.n}") 

    def cube(self):
        print(f"The cube is {self.n*self.n*self.n}")    

    def squareroot(self):
        print(f"The squareroot is {self.n**1/2}")    


a=Calculator(4)
a.square()        
a.cube()        
a.squareroot()        
>>>>>>> ba094f4a08dfba3bdcb53ba807ddb4e4172c4b8e
