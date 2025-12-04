""" 
Object Oriented Programming
Class :- Blue print of a object
Object :- Instance of a class
In oop , before desigining objects , we design classes.
oop simulates with real world applications.
In today'sworld all the modern applications are developed using oop concepts.

Syntax of Class:
class ClassName:
    members of the class
'''''

#example:
class Mobile:
    RAM = 8
    os = "ioS"
    color = "Black"


Iphine16 = Mobile()
print("Ram of Iphone16:", Iphine16.RAM )
Iphone17 = Mobile()
print("Ram in Iphone17:", Iphone17.RAM )
 

 #instance methods
# class mobile:
#     os = "macOS"
    
#     def Display(a): #instance method
#         print("welcome to my app")
        
# Iphone18 = mobile()
# print("Iphone18.Os)
# Iphone16 = mobile()
# Iphone18.Display()
# print("Iphone16.Os)

In Python, Functions defined inside the class are called as Instance Method.
Why we called this Instance Method because this instance method is directly associated with instance /object of the class.

This Instance Method always take first parameter as Self, it is by convention, not compulsory to always name this as self.
When we called Instance Method in Python, Python Automatically pass a argument to instance method, that argument is basically instance / object of the class.
To Capture this argument we have a define a parameter inside instance method.
This is named as self only to represent instance of  that class. 

Attributes of class are stored as dictionary in memory.
attributes names are stored as string in dictionary.



write ha  program to create a class with name student_management system,
define common attributes like classroom(A Block Room no 101),
subjeects List(python,DBA , data Structure),
Define Accept() as imstance method to store student specific information like
name , roll no, mobile no.
Define Display() as instance method to display all information entered by the student.
Define 10 different students as Instance of class.

sol 



"""
class Student_Management_System():
    classroom = "A Block Room no 101"
    subjects_list = ["Python", "DBA", "Data Structure"]
    
    def Accept(self, name, roll_no, mobile_no):
        self.name = name
        self.roll_no = roll_no
        self.mobile_no = mobile_no
    
    def Display(self):
        print("Classroom:", self.classroom)
        print("Subjects List:", self.subjects_list)
        print("Name:", self.name)
        print("Roll No:", self.roll_no)
        print("Mobile No:", self.mobile_no)

student1 = Student_Management_System()
student1.Accept("Alice", 1, "1234567890")
student1.Display()
student2 = Student_Management_System()
student2.Accept("Bob", 2, "0987654321")
student2.Display()
student3 = Student_Management_System()
student3.Accept("Charlie", 3, "1122334455")
student3.Display()
student4 = Student_Management_System()
student4.Accept("David", 4, "2233445566")
student4.Display()
student5 = Student_Management_System()
student5.Accept("Eve", 5, "3344556677")
student5.Display()
student6 = Student_Management_System()
student6.Accept("Frank", 6, "4455667788")
student6.Display()
student7 = Student_Management_System()
student7.Accept("Grace", 7, "5566778899")
student7.Display()
student8 = Student_Management_System()
student8.Accept("Hannah", 8, "6677889900")
student8.Display()
student9 = Student_Management_System()
student9.Accept("Ivy", 9, "7788990011")
student9.Display()
student10 = Student_Management_System()
student10.Accept("Jack", 10, "8899001122")
student10.Display()
