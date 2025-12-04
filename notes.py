# #types of functions
# # 1. predefine function:-
# # Require calling
# # Function defination Already present in library ,

# # 2. User define function 
# # User define function in Python:
# # Require  function decleration and function calling 

# # Syntax....

# # def functionname(parameters): //function defination:working

# # statement 
# #   or
# # statements

# # functionname(arguments) //Function calling(execute)    arguments:ya vo values ha vo ham function ma dale ga

# #example progeam

# def fun1():
#     print("hello")


# fun1()  
# # Note : By default all the functions in pythons return None object until we return a specific value 
# print(fun1())  #none return krta ha kyoki function ma return nhi ha

# #function with return staatement 
# def fun2():
#     return "hello"


# print(fun2()) #(isma temperory memory ma store karta ha and vvo actuall ma visible nhi hoti or na he utilise kr sakte)
# mess = fun2()#isma permanent store hoti ha jo ham baad ma b utilize kr sake
# print(mess)

# #functons with parameters 


# def fun3(x,y):  #here x and y are parameters
#     return x*y

# res = fun3(x=2,y=3) #2,3 are arguments 
# print(res)


#default arguments in function
# if we dont provide any arguments while calling the function then default arguments will be considered
#example program
# def fun4(x,y=10):
#     return x*y
# res = fun4(2,6) #here y will take default value 10
# print(res)
#imp:- All optional parameters must be placed after all required parameters in function defination 
#we cannot place required parameters after optional parameters  , this will give syntax error

#Special function :- sometimes we require a function where the list parameters are not known in advance
# for this we use special function with *args and **kwargs 
#*args :- this is used to pass a variable number of non keyword arguments to a function

#example program with *args
# def fun5(*num):
#     for x in num:
#         print(x)
# fun5(1,2,3,4,5)
#*num accepts multiple inputs and pack all in the form of  tuple 

#example proogram 
def  fun6(*num):
    total = 1
    for x in num:
        total = total * x
    print(total)

fun6(1,2,3,4,5)


#more examples
#write a program to design a student management system using functions
# 1.Greet() function on start of this application
# display a message "welcome to student management system app"
# 2. validate_registration() this functon will accept student registration number as input and validate the number is valid or not 
# registration number must be in between 1 to 200 
#3. Login () accept a valid message as input from 
#validate_registration() function and display a message "you are successfully logged in"
#otherwise display "Login failed"
#def greet():
#     print("Welcome to student management system app")
# greet()
# def validate_registration(reg_no):
#     if reg_no >=1 and reg_no <=200:
#         return True
#     else:
#         return False
# def login(is_valid):
#     if is_valid:
#         print("You are successfully logged in")
#     else:
#         print("Login failed")
# reg_no = int(input("enter your registration number: "))
# is_valid = validate_registration(reg_no)
# login(is_valid)


#now design 3 different module in your application
#module1 with name Search_Student.py
#module2 with name Add_Student.py
#module3 with name Delete_Student.py
#add a new file with name index.py
#now your file start with index.py file
#here you will display welcome message with already design 
#then show the menue to the user 