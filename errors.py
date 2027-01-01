# Validate user input
try:
    age = int(input("Age: "))
except ValueError:
    print("Please enter a number")

print (f"the age is {age}")