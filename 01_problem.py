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
