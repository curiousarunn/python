#wap that accept the length of three sides of a triangle as input. The program  should indicate whether or not the triangle iss a right-angled triangle.(use pythagorean theorem)Also find out its area using heron's formula
a = float(input("Enter length of side a: "))
b = float(input("Enter length of side b: "))
c = float(input("Enter length of side c: "))
hypotenuse = max(a, b, c)
side1 = min(a, b, c)
side2 = a + b + c - hypotenuse - side1
if hypotenuse**2 == side1**2 + side2**2:
    print("The triangle is a right-angled triangle.")
else:
    print("The triangle is not a right-angled triangle.")
s = (a + b + c) / 2
area = (s * (s - a) * (s - b) * (s - c)) ** 0.5
print("Area of the triangle is:", area)
