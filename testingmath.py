import calc
print(calc.add(4,5))
print(calc.sub(10,5))
print(calc.mul(4,5))
help(calc.div)
import sys
print(sys.path)  #ye path btata ha jaha jaha python module ko search krta ha
sys.path.append("D:/pythoncode")  #new path add krne k liye
print(sys.path)


# asa ek sath jada dal sakte ha
# from calc import add,sub #import specific functions
# print(add(10,20))
# print(sub(30,15))
#drawback :overwrite ho skta ha agr same name ka function dusre module me ha to 
# example
def add():
    print("hey buddy")

print(calc.add(4,5))  #ye calc module ka add call ho ga
add()  #ye uper define wala add call ho ga


