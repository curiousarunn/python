# t=10,20,30
# print(t,(type(t)))

# #tuple of length 1
# t1=(10,)  #last ma comma lagani jaruri hai
# print(t1,(type(t1)))


# t2=39,
# print(t2,(type(t2)))

# t3=209.3,
# print(t3,(type(t3)))


# t=tuple(range(2,11,2))
# print(t,(type(t)))

# t=tuple(range(1,41,5))
# print(t,(type(t)))


# t=tuple(range(2,11,2))
# print(t)
# for num in t:
#     print(num,end=' ')
# print()
# print(t[0],t[-1],t[2],t[0:2],t[-2:],t[::-1],sep="\n")


# t=(10,12.3,"hello",True,20+30j,[10,20,30],(1,2,3),{10,20,30},{'a':10,'b':20})
# for i in t:
#     print(i,(type(i)))

# t=(10,12.3,"hello",True,20+30j,[10,20,30])

# t[-1][0]=100
# print(t)
# #t[-1][1]=200  #tuple ke andar list hai to uske element change kar sakte hai
# t=(10,12.3,"hello",True,20+30j,[10,20,30])
# t[-1].append(40)
# print(t)


# #packing and unpacking of tuple
# t=10,20,30,40,50  #packing
# print(t,(type(t)))
# a,b,c,d,e=t  #unpacking
# print(f"a:{a} b:{b} c:{c} d:{d} e:{e}")

# t=10,20,30,40,50  #packing
# print(t)
# a,*b,c=t  #* lagane se b me 20,30,40 aa jayega
# print(f"a:{a} b:{b} c:{c}")

#swapping of two numbers
# num1=int(input("Enter num1:"))
# num2=int(input("Enter num2:"))
# print(f"Before swapping num1:{num1} num2:{num2}")
# num1,num2=(num2,num1)
# print(f"After swapping num1:{num1} num2:{num2}")

#fibonacci series
# n=int(input("Enter n:"))
# a,b=0,1
# count=1
# print("Fibonacci series:")
# while count<=n:
#     print(a,end=' ')
#     a,b=b,a+b
#     count+=1
# print()

#fibonacci series using tuple
# num1,num2=0,1
# for i in range(10):
#     print(num1,end=' ')
#     num1,num2=num2,num1+num2

a,b,c,d=map(int,input("Enter 4 numbers:").split())
print(f"a:{a} b:{b} c:{c} d:{d}")
print(a,b,c,d)