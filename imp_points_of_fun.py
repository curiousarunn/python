# # def greet():
# #     return "hello world"

# # res = greet()
# # print(res)
# # example 2 yaha sirf address da ga 
# def greet():
#     return "helloworld"

# res = greet
# print(res)
# # ek or tarika ha call karne ka isma res ko he function bna diya(bina paranthesis k address deta ha)
# def greet():
#     return "hello world"

# res = greet
# print(res())


# # 1.we can store function in a variable
# # 2.we can pass a function as a parameter to another function
# # 3.we can return reference of a function from a functtion
# # 4.we can store a function in any datasets

# #2nd imp point for function 
def greet():
    return "hello world"

def test(para):

    print(para())

greet()
test(greet)  #yaha para ko greet ka adress de ga soo greet he call ho jay ga   ,,,, means para =greet
# #passing ref of functon to another fun ||^


# # def outer():
# #     print("hello from outer function")
# #     def inner():
# #         print("hello from inner function")
# #     inner()
# # outer()


# ###
# def outer():
#     print("hello from outer function")
#     def inner():
#         print("hello from inner function")
#     return inner # address retun kre ga 
    
# inner = outer()
# inner()

# #####

# def greet():
#     return "hello"

# def test(fun): #fun is holding the ref of greet
#     print(fun())
#     return fun #returning the ref of fun

# print(greet())
# res=test(greet) #passing ref of greet
# print(res())