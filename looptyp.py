# start = 10
# end = 20
# for i in range(start, end , 2):
#     print(i)


# start = 120
# end = 20
# for i in range(start, end , -2):
#     print(i)

#example program to unnderstand different parameters of print

# print("hello","world","welcome")
# print("hello","world","welcome",sep='-')
# print("hello","world","welcome",sep='/')
# print("helloworld",end="--- ")
# print("tingle bingle")

#wap to print a string in single line using loop
# s = "Hello World everyone"
# for i in s:
#     print(i,end=" ")


# wap a program to accept range from the user and print all natural number between in the range in assending and decending order
# start= int(input("Enter the starting number = "))
# end = int(input("Enter the ending number = "))
# print("ascending order: ")
# for i in range(start, end + 1):
#     print (i,end=" ")

# print("decending order: ")
# for i in range(end, start-1, -1):
#     print (i,end=" ")

# wap tp accept date in the form of date, month and year print the result as month-date-year
# print()
# date =int(input("Enter the date = "))
# year =int(input("Enter the year = "))
# month =int(input("Enter the month = "))
# print(month,date,year,sep="-")

#wap to add odd number 

start=int(input("Enter the start number = "))
end=int(input("enter the end number = "))
sum=0
for i in range(start,end):
    if i%2!=0:
        sum+=i
print(sum)