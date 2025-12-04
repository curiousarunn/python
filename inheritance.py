''' Inheritance 
inheritance is the mechhanism of acquiring some attributes of any existing class type into new class type
:one of the core concept of OOP
:establishes a relationship between the existing class and new class
:establish a superclass and subclass relationship
:establish "is-a" relationship

BENIFITS OF INHERITANCE
:code reusability
:Put code in one class, use it in all subclasses
:write general purose code esigned for subtype that works for all subtypes
:a super class defines general set of functionality , whereas subclasses define functionality specific to them'''


class Employee:
    def __init__(self, eid, name):
        self.eid = eid
        self.name = name

class RegEmp(Employee):
    def __init__(self, eid, name, basic, hra, fooding):
        super().__init__(eid, name)
        self.basic = basic
        self.hra = hra
        self.fooding = fooding
        self.salary = self.basic + self.hra + self.fooding

    def __str__(self):
        return f" {self.eid} {self.name} {self.basic} {self.hra} {self.fooding}"



class DWEmp(Employee):
    def __init__(self, eid, name, dw, nod):
        super().__init__(eid, name)
        self.dw = dw
        self.nod = nod
        self.salary = self.dw * self.nod
    
    def __str__(self):
        return f" {self.eid} {self.name} {self.dw} {self.nod} {self.salary}"
    
re = RegEmp(101, "Alice", 90000, 10000, 7000)
print(re)

dw = DWEmp(202, "james" , 500, 20)
print(dw)

























