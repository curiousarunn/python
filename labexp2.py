#consider the string to Python Perform the following operations: Count the number of alphabets in the givenstring.To extract characters in the given ,range from the given string.Check if the string is alphanumberic or not.

a = "Hello World"
  
count = sum(ch.isalpha() for ch in a)
print("Alphabets:", count)
s = int(input("start index: "))
e = int(input("end index: "))
print("Extracted String:", a[s:e])
print("Is Alphanumeric?:", a.isalnum())
