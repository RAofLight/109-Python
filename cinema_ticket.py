# input()
name = input("Enter your name: ")
age = int(input("Enter your age: "))

# Function using if/elif/else
def print_receipt(name, age, price):
      print("---CINEMA RECEIPT---")
      print(f"Customer: {name}")
      print(f"Age: {age}")
      print(f"Total Price: {price} ")
      print("--------------------")
# if/elif/else      
if age >= 65:
       price = "$8.00"
elif age >= 12:
        price = "$12.00"
else:
        price = "$5.00"

print_receipt(name, age, price)