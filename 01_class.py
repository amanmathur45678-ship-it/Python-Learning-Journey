class Employee:
        language="py"    #this is an class attribute
        salary=1200000

harry=Employee()
harry.name="harry"
print(harry.name,harry.salary,harry.language)

rohan=Employee()
# rohan.name="rohan" #this is an instance/object attribute
print(rohan.name,rohan.salary,rohan.language)

#here name is object/instance attribute and salary and language are 
#class attributes as they directly belong to the class