######## LAMBDA FUNCTION #########
# can be define using the keyword lambda 

#few constraints
# 1.they are syntactically restricted to a single expression(i.e they are one line fun)
#2.lambda fun cannot contain commands, and they cannot more than one expression
# 3. can take any nummber of arguments(including optional arguments)and returns the value of single expression 

#example
var= lambda x,y: x**y 

print(var(2,3))

print((lambda x,y: x**y)(2,3))

print((lambda a,b,c:a+b+c)(1,2,3))


print((lambda *var:sum(var))(1,3,6,3,677,8))


lst=["tomy","james","anya","ana","manik","rameshwar"]
print(lst)
lst.sort(key=len)  #key ko jo da ga uske according sort kre ga
print(lst)


#last name k according sort ho rha
lst=["tomy","james","anya","ana","manik","rameshwar"]
print(lst)
def lastchar(name):
    return name[-1]

lst.sort(key=lastchar)
print(lst)

#by lambda 
lst=["tomy","james","anya","ana","manik","rameshwar"]
print(lst)
lst.sort(key=lambda n:n[-1])
print(lst)