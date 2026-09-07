<<<<<<< HEAD
class Employee:
    salary=234
    increment=20

    @property
    def salaryAfterincrement(self):
        return (self.salary + self.salary * (self.increment/100))

    @salaryAfterincrement.setter 
    def salaryAfterincrement(self,salary):
        self.increment=  ((salary/ self.salary) -1)*100

        
e=Employee()

e.salaryAfterincrement=23

print(e.salaryAfterincrement)
# print(e.increment)




=======
class Demo:
    a=4


o=Demo()
print(o.a)
o.a=0
print(o.a)
print(Demo.a)
>>>>>>> ba094f4a08dfba3bdcb53ba807ddb4e4172c4b8e
