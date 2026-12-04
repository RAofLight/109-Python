print("-----if/elif/else-----\n")

# Example 1
money = 7

if money >= 10:
      print("You can buy a coffee")
else:
      print("Not enough money for coffee")

# Example 2
age = int(input("Enter your age: "))

if age >= 18:
     print("You are elegible to vote")
else:
      print("You are too young to vote")

# Example 3 (Mini-challenge)
score = int(input("Enter your score: "))
if score >= 90:
     print("Grade: A")
elif score >= 80:
     print("Grade: B") 
elif score >= 70:
     print("Grade: C")
else:
     print(" Grade: F")


# Example 4 - strings
secret_word = "python"

user_guess = input("Guess the secret word: ")

if user_guess == secret_word or user_guess == secret_word.upper():
     print("You got it")
else:
     print("Try Again")

# -----Functions-----
print("\n--Functions--\n")

# Example 1
def say_hello():
     print("Hola, bienvenidos a Python")

say_hello()
say_hello()

# Example 2
def say_hola(name):
    print(f"Hola {name}")

say_hola("Ryan-Anthony")
say_hola("Aaron")
say_hola("Thai")
say_hola("Kydani")
say_hola("Shanee")

# Example 3
def say_bienvenidos(username):
      print(f"Bienvenidos {username} a python!")

say_bienvenidos("Leo")

# Example 4
def print_full_name(first_name, last_name):
      print(f"Hola {first_name} {last_name}!")

print_full_name("Ryan-Anthony", "Shephard")

# Example 5
# define the function
def print_course_information(course_name, professor_name):
      print(f"The course {course_name} is taught by {professor_name}.")

# getting the values using the function input() from python
course = input("Enter the course name: ")
professor = input("Enter the professor name: ")

# calling the functionn and sendingthe 2 args
print_course_information(course, professor)