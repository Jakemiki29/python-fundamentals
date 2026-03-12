import os
os.system('cls' if os.name == 'nt' else 'clear')

# integer
age = 25

# string
name = "Alice"

# print statements
print(age)
print("Hello, World!")
print(name)

# float
price = 9.99
temperature = 21.5

# Booleans - True or False have to be capitalized.
# For decision making.
is_logged_in = True
is_admin = False
  
# variable reassignment
score = 10
print(score)
score = 20
print(score)

# Arthmetic operations
a = 10
b = 5

# Addition
print(5 + 3)

# Subtraction
print(10 - 4) 

# Multiplication
print(6 * 7)

# Division
print(20 / 5)

# Modulus: gives the remainder of the division
print(5 % 2)


# Comparison operators
# Double equals (==) is used for comparison
# Not equals (!=) is used to check if values are not equal

print (5 == 5)  # True
print (5 == 3)  # False

print (5 != 3)  # True
print (5 != 5)  # False

# Greater than
print (8 > 10)  # False

# Greater than or equal to
print (age >= 18)  # True

# Less than
print (8 < 10)  # True

# Less than or equal to
print (8 <= 8)  # True


# User input
# Programs often need input from users. The input() function allows us to get user input as a string.
# Allows the program to be interactive.
user_name = input("Enter your name: ")
user_age = input("Enter your age: ")

# String concatenation and f-strings
print("Hello, " + user_name + "! You are " + user_age + " years old.")
print(f"Hello, {user_name}! You are {user_age} years old.")

# Conditional statements
# Decision making is done using conditional statements like if, elif, and else.
# if statement

age = 20
if age >= 18:
    print("You are an adult.")
    print("This will be printed if the condition is True.")
else:
    print("You cannot vote yet.")

# Multiple conditions with elif
score = 85
if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
else:
    print("You need improvement")


# Python checks conditions top to bottom.

# Logical operators
age = 20
has_id = True
if age >= 18 and has_id:
    print("You can enter the club.")

day = "Saturday"
if day == "Saturday" or day == "Sunday":
    print("It's the weekend!")

# Casting (converting)
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

total = num1 + num2
print("The result is " + str(total))

score =  int(input("Enter your exam score: "))

if score >= 90:
    print("Excellent!")
elif score >= 80:
    print("Great job!")
elif score >= 70:
    print("Good effort.")
else:
    print("Keep practicing.")