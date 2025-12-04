#Write a program to implement an employee management system using classes,instances,and methods.
class Department:
    def _init_(self,did,dname,location):
        self.did=did
        self.dname=dname
        self.location=location
    def _str_(self):
        return f"""
Department ID: {self.did}
Name: {self.dname} 
Location: {self.location}"""
class Employee:
    def _init_(self,eid,name,dept):
        self.eid=eid
        self.name=name
        self.dept=dept
    def change_salary(self,new_sal):
        self.sal=new_sal
    def _str_(self):
        return f"""
Employee ID: {self.eid}
Name: {self.name} 
Salary: {self.sal}
Department: {self.dept}"""
class Dailywage(Employee):
    emp_type="Daily Wage"
    def _init_(self,eid,name,sal,dept,days_worked):
        super()._init_(eid,name,dept)
        self.sal=sal
        self.days_worked=days_worked
    def calculate_salary(self):
        return self.sal * self.days_worked
    def _str_(self):
        return f"""
{super()._str_()}
Days Worked: {self.days_worked}
Total Salary: {self.calculate_salary()}"""
class Regular(Employee):
    emp_type="Regular"
    def _init_(self,eid,name,sal,dept):
        super()._init_(eid,name,dept)
        self.sal=sal
    def calculate_salary(self):
        return self.sal
    def _str_(self):
        return f"""
{super()._str_()}
Total Salary: {self.calculate_salary()}"""
print("Employee Management System".center(100,"-"))
print("1.Insert Employee Details\n2.Update Salary\n3.Delete Employee Record\n4.Search Employee\n5.Display All Employees\n6.Print all Departments\n7.Exit")
emp_list=[]
dept_list=[]
while True:
    choice=int(input("Enter your choice: "))
    if choice==1:
        emp_type=input("Enter Employee Type(Daily/Regular): ").lower()
        eid=int(input("Enter Employee ID: "))
        name=input("Enter Employee Name: ")
        sal=int(input("Enter Salary: "))
        did=int(input("Enter Department ID: "))
        dname=input("Enter Department Name: ")
        location=input("Enter Department Location: ")
        dept=Department(did,dname,location)
        dept_list.append(dept)
        if emp_type=="daily":
            days_worked=int(input("Enter Days Worked: "))
            emp=Dailywage(eid,name,sal,dept,days_worked)
        else:
            emp=Regular(eid,name,sal,dept)
        emp_list.append(emp)
        print("Employee Added Successfully")
    elif choice==2:
        eid=int(input("Enter Employee ID to update salary: "))
        for emp in emp_list:
            if emp.eid==eid:
                new_sal=int(input("Enter New Salary: "))
                emp.change_salary(new_sal)
                print("Salary Updated Successfully")
                break
        else:
            print("Employee Not Found")
    elif choice==3:
        eid=int(input("Enter Employee ID to delete: "))
        for emp in emp_list:
            if emp.eid==eid:
                emp_list.remove(emp)
                print("Employee Deleted Successfully")
                break
        else:
            print("Employee Not Found")
    elif choice==4:
        eid=int(input("Enter Employee ID to search: "))
        for emp in emp_list:
            if emp.eid==eid:
                print(emp)
                break
        else:
            print("Employee Not Found")
    elif choice==5:
        for emp in emp_list:
            print(emp)
            print("-"*50)
    elif choice==6:
        for dept in dept_list:
            print(dept)
            print("-"*50)
    elif choice==7:
        print("Exiting Employee Management System")
        break
    else:
        print("Invalid Choice")