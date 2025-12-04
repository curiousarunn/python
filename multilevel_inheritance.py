class Employee:
    def __init__(self, eid, name):
        self.eid = eid
        self.name = name

# class RegEmp(Employee):
#     def __init__(self, eid, name, basic, hra, fooding):
#         super().__init__(eid, name)
#         self.basic = basic
#         self.hra = hra
#         self.fooding = fooding
#         self.salary = self.basic + self.hra + self.fooding

#     def __str__(self):
#         return f" {self.eid} {self.name} {self.basic} {self.hra} {self.fooding}"



# class DWEmp(Employee):
#     def __init__(self, eid, name, dw, nod):
#         super().__init__(eid, name)
#         self.dw = dw
#         self.nod = nod
#         self.salary = self.dw * self.nod
    
#     def __str__(self):
#         return f" {self.eid} {self.name} {self.dw} {self.nod} {self.salary}"
    
# re = RegEmp(101, "Alice", 90000, 10000, 7000)
# print(re)

# dw = DWEmp(202, "james" , 500, 20)
# print(dw) 
class Developer():
    def __init__(self,pl,workexp):
        self.pl=pl
        self.workexp=workexp
class Manager(Employee,Developer):
    def __init__(self,eid,name,pl,workexp,designation):
        Employee.__init__(self,eid,name)
        Developer.__init__(self,pl,workexp)
        self.designation=designation
    def __str__(self):
        return f"Eid: {self.eid} | Name: {self.name} | Designantion: {self.designation}"
class Director(Manager):
    def __init__(self,eid,name,pl,workexp,designation,area):
        super().__init__(eid,name,pl,workexp,designation)
        self.area=area
    def __str__(self):
        return f"Eid: {self.eid} | Name: {self.name} | Programming Language: {self.pl} | Work Experience: {self.workexp} || Designantion: {self.designation} | Area: {self.area}"
emp=Director(101,"John","Python",5,"Director","Accounts",)
print(emp)