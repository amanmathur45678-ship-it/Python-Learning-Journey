class Employee:
    language="python"
    salary="1200000"
    def getinfo(self):
         print(f"The Language is {self.language}.The salary is a {self.salary}")
    @staticmethod
    def greet():
         print("good morning")

aman=Employee() #aman is object
aman.language="javascript"#this is an instance attribute

aman.getinfo() #aman.get info() automatically convert to Employee.getinfo(aman)
# Employee.getinfo(aman)
aman.greet()