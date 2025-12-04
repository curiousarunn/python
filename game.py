# #num guessing game 
# import random
# rnum = random.randint(1,100)
# c = 0
# while (True):
#     c+=1
#     guess=int(input("Guess the number "))
#     if guess<rnum:
#         print("Your guess is too low")
#     elif guess>rnum:
#         print("your guess is too high")
#     else:
#         break

# print("congragulation u have guess the number in",c," chances")
c=0
num=int(input("enter a number"))
while num>0:
    num=num//10
    c+=1

print(c)