print("Hello world from python") # string
print(72) # integer (int)
print(9.99) # float
print(True) #boolean (bool)

# comment goes here

"""
docstring
This is
a
mutli line comment
"""

#Variables
name = "Ryan-Anthony" # string
last_name = "Shephard" # string
age = 43 # integer
attended_class = True # boolean
PI = 3.1416 # constant
ZIP_CODE = 32909 # constant

print(name)
print(PI)

# Concatination (puttingthings together)
print("My name is "  +  name  +  " and I am "  +  str(age)  +   " years old")
# f-strings
print(f"My name is {name} and I am {age} years old")

# Data types with Type()
print(type(name)) # <class 'str'>
print(type(43)) # <class 'int'>
print(type(27.99)) # <class 'float'>
print(type(False)) # <class 'bool'>

# input()
value1 = int(input("Enter the first value: "))
value2 = int(input("Enter the second value: "))

print(f"Addition value1 + value2 = {value1 + value2}") # addition
# print(int(value1) + int(value2))

print(f"Subtraction value1 - value2 = {value1 - value2}") # subtraction