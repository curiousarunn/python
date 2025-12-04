#Write a program to reverse every kth row in a matrix
lst=[]
count=int(input("Enter number of rows"))

for i in range(count):
  cl=[]
  for i in range(count):
   cl.append(int(input("Enter num")))
  lst.append(cl)
  
rownum=int(input("Enter the row num to reverse"))
for i in range(len(lst)):
    if i==rownum:
        lst[i]=lst[i][::-1] 

for i in lst:
    for j in i:
        print(j,end=" ")
    print()