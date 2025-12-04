def add(x,y): return x+y
def sub(x,y): return x-y
def mul(x,y): return x*y
def div(x,y):return x/y if y!=0 else "Error! Division by zero."

choice = int(input())
a = float(input())
b = float(input())

if choice==1: print(add(a,b))  
elif choice==2: print(sub(a,b))
elif choice==3: print(mul(a,b))
elif choice==4: print(div(a,b))
else: print("Invalid choice!")