class Employee:
    language="python"
    salary="1200000"

    def __init__(self,name,salary,language):  #dunder method is automatically called 
        self.name=name
        self.salary=salary
        self.language=language
        print("iam creating a onject")


    def getinfo(self):
         print(f"The Language is {self.language}.The salary is a {self.salary}")

    @staticmethod
    def greet():
         print("good morning")
    
aman=Employee("aman", 130000 ,"java script") #aman is object

print(aman.name,aman.salary,aman.lanuage)

