# n = int(input("Enter a number: "))
# if n>=0:
#     print(n, "is a positive number")
# else:
#     print(n, "is negative ")

# # Example of if-else if statement 
# n = int(input("Enter a number: "))
# if n>0:
#     if n%2==0:
#         print(n, "is a positive even number")

# Example of if-else inside  if-else statement
# n = int(input("Enter a number: "))
# if n>0:
#     if n%2==0:
#         print(n, "is a positive even number")
#     else:
#         print(n, "is a positive odd number")    
# else:
#     if n%2==0:
#         print(n, "is a negative even number")
#     else:
#         print(n, "is a negative odd number") 

# #example of elif ladder
# int = int(input("Enter an integer: "))
# if int==0:
#     print(int, "is zero")
# elif int>0:
#     print(int, "is a positive number")
# elif int<0:
#     print(int, "is a negative number")
# else:
#     print(int, "is not a number")

#match case
#Used to check multiple conditions
#example program match case
# int = int(input("Enter an integer: "))
# Q1 Write a Program to accept Registration Number and Percentage from student according to below defined criteria, assign them club
# a. Registration Number between 1 to 50 and percentage between 80 to 100 : - IEEE Club
# b. Registration Number between 51 to 100 and percentage between 70 to 80 : - ECO Club
# .Registration Number between 101 to 151 and percentage between 80 to 90 : - NCC Club
# d. Registration Number between 151 to 200 and percentage between 90 to 100 : - NSS Club
# To Check all these condition first ask user to enter a pin equal to 123|
# ...existing code...

# Q1 Club assignment program
pin = int(input("Enter pin: "))
if pin == 123:
    reg_no = int(input("Enter Registration Number: "))
    perc = float(input("Enter Percentage: "))
    if 1 <= reg_no <= 50 and 80 <= perc <= 100:
        print("IEEE Club")
    elif 51 <= reg_no <= 100 and 70 <= perc <= 80:
        print("ECO Club")
    elif 101 <= reg_no <= 151 and 80 <= perc <= 90:
        print("NCC Club")
    elif 151 <= reg_no <= 200 and 90 <= perc <= 100:
        print("NSS Club")
    else:
        print("No club assigned based on the given criteria.")
else:
    print("Invalid pin. Access denied.")

