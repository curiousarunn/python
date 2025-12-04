#list dict loops 
lst = ["red", "green", "blue", "yellow", "white", "black"]

for color in lst:
    print(color)
print()

d = {101:"james", 102:"anna", 103:"mike", 104:"sara"}
print("keys of dictionary:")
for i in d.keys():
    print(i,end=" ")

print()
print("values of dictionary:")
for i in d.values():
    print(i,end=" ")

print()
print("items of dictionary:")
for eid, name in d.items():
    print(eid, ":", name)