p1 = float(input("Price 1: "))
p2 = float(input("Price 2: "))
p3 = float(input("Price 3: "))
p4 = float(input("Price 4: "))
p5 = float(input("Price 5: "))

# calculate total, discount (10%), and final amount
total = p1 + p2 + p3 + p4 + p5
discount = total * 0.10
final_price = total - discount
# show results
print("Total:", total)
print("Discount (10%):", discount)
print("Final price:", final_price)