# class A:
#     def __init__(self): #dunder init__ b bolte ha isa
#         print("Constructor called")

#     name="ABC"
#     def F():
#         print("Hello")

# obj = A()
# print(obj.name)
# print(obj.F)


# #process of linking Function calling with function defination is known as binding.
# #initilizer Methods
# """special type of method automaticall get called, when we create instance os class.
# this method will initialize class attributes and innstance methods.
# allways take self as first parameter.
# decleared with __init__(self):
# known as initilizer /constructor /dunder init
# initilizer without parameters is default constructor
# if initilizer with parameters is parameterized constructor
# """

# #program on initilizer and its usage in Application development 
# class Music_Player_App:
#     def __int__(self):
#         print("Welcome to the world of Music and Melodies")



# #Example program on  Paramterized Constructor

# class Music_Player_App:
#     def __int__(self, name):
#         print(f"Hi {name} Welcome to the world of Music and Melodies")
#         print(f"Dear {name} What you want me to play")


# n = input("Enter Your Name")
# obj = Music_Player_App(n)

#Write a program to create class with name My_Books_lab
#on execution  of this program user get promt to enter
#userid(user1) and pin(123)
#on successful validation of userid and pin , user is allow to access books.


# Program to demonstrate Parameterized Constructor

class My_Books_lab:
    def __init__(self, userid, pin):
        # check login details
        if userid == "user1" and pin == 123:
            print(f"Welcome {userid}! Access granted to your book collection ")
            self.access_books()
        else:
            print("Invalid UserID or PIN. Access Denied!")

    def access_books(self):
        print("Here are your available books:")
        print("1. Python Programming")
        print("2. Machine Learning Basics")
        print("3. Data Science with Pandas")
        print("4. Artificial Intelligence Essentials")


# main program
userid = input("Enter your UserID: ")
pin = int(input("Enter your PIN: "))

obj = My_Books_lab(userid, pin)


"""Inheritance in Python:-
Using Existing Class features in to new class.
This feature of opp is considered as a big revolution in the field of software development because
With the help of inheritance we can easily update Software, upgrade software, extend software features.
Save lots of time as for any change we donot need to start from the begining, we just have add more feature and reuse existing feature.
Important Points.
1. In inheritance always create object of child class.
2. To reuse existing class function in to new class, we have atleas 1 new feature in new class.
Terms related to inheritance
Base class / Super class / Parent Class
Derived Class / Sub class /child class """



# Example program on Single Inheritance

class Parent:
    def fun1(self):
        print("This is Parent class function")
class Child(Parent):
    def fun2(self):
        print("This is Child class function")
obj = Child()
obj.fun1()
obj.fun2()

# Example program on multilevel Inheritance

class Parent:
    def fun1(self):
        print("This is Parent class function")
class Child(Parent):
    def fun2(self):
        print("This is Child class function")
class GrandChild(Child):
    def fun3(self):
        print("This is GrandChild class function")
obj = GrandChild()
obj.fun1()
obj.fun2()
obj.fun3()