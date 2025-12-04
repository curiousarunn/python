database=[]

def createDB():
    count = int(input("Enter the no of students"))
    record={}
    for i in range(count):
        record["rno"]=int(input("Enter rollno"))
        record["name"]=input("Enter name")
        record["branch"]=input("Enter branch")
        record["sem"]=int(input("Enter sem"))
        record["cgpa"]=float(input("Enter cgpa"))

    database.append(record)

def printDb():
    for rec in database:
        print(rec)

print(createDB())
print(printDb())

def search():
    rno=int(input("Enter rollno to search"))
    for rec in database:
        if rec["rno"]==rno:
            print("Record Found")
            print(rec)
            break
    else:
        print("Record Not Found")