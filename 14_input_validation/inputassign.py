# 24


## Problem 1


# Problem 1: Valid Marks
marks = int(input("Enter marks from 0 to 100: "))
while marks < 0 or marks > 100:
    print("Invalid marks. Please enter a value from 0 to 100.")
    marks = int(input("Enter marks from 0 to 100: "))
print("Accepted marks:", marks)

## Problem 2


# Problem 2: Positive Integer
number = int(input("Enter a positive integer: "))
while number <= 0:
    print("The number must be greater than 0.")
    number = int(input("Enter a positive integer: "))
print("Accepted number:", number)


## Problem 3


# Problem 3: Age Validation
age = int(input("Enter your age (0 to 120): "))
while age < 0 or age > 120:
    print("Invalid age. Enter an age from 0 to 120.")
    age = int(input("Enter your age (0 to 120): "))
print("Accepted age:", age)


## Problem 4


# Problem 4: Menu Choice
print("1. View profile")
print("2. Edit profile")
print("3. Settings")
print("4. Exit")
choice = int(input("Choose an option (1-4): "))
while choice < 1 or choice > 4:
    print("Invalid choice.")
    choice = int(input("Choose an option (1-4): "))
print("You selected option", choice)


## Problem 

# Problem 5: Password Length
password = input("Enter a password with at least 8 characters: ").strip()
while len(password) < 8:
    print("Password must contain at least 8 characters.")
    password = input("Enter a password with at least 8 characters: ").strip()
print("Password accepted.")


## Problem 6


# Problem 6: Temperature Range
temperature = float(input("Enter temperature from -20 to 45: "))
while temperature < -20 or temperature > 45:
    print("Temperature must be from -20 to 45.")
    temperature = float(input("Enter temperature from -20 to 45: "))
print("Accepted temperature:", temperature)


## Problem 7


# Problem 7: Withdrawal Validation
balance = 5000
amount = float(input("Enter withdrawal amount: "))
while amount <= 0 or amount > balance:
    print("Enter an amount greater than 0 and no more than the balance.")
    amount = float(input("Enter withdrawal amount: "))
balance = balance - amount
print("Withdrawal successful.")
print("Remaining balance: ₹", balance)


## Problem 8


# Problem 8: Username Validation
username = input("Enter a username: ").strip()
while len(username) < 5 or " " in username:
    print("Username needs 5 or more characters and no spaces inside.")
    username = input("Enter a username: ").strip()
print("Accepted username:", username)


## Problem 9


# Problem 9: Divisible Number
number = int(input("Enter a positive number divisible by 3 and 5: "))
while number <= 0 or number % 3 != 0 or number % 5 != 0:
    print("Enter a positive number divisible by both 3 and 5.")
    number = int(input("Enter a positive number divisible by 3 and 5: "))
print("Accepted number:", number)


## Problem 10


# Problem 10: Limited PIN Attempts
secret_pin = "2468"
attempts = 0
correct = False
while attempts < 3 and not correct:
    pin = input("Enter your PIN: ")
    if pin == secret_pin:
        correct = True
        print("PIN correct. Access granted.")
    else:
        attempts = attempts + 1
        print("Incorrect PIN.")
if not correct:
    print("Access denied.")


## Problem 11


# Problem 11: Number Within a Range
number = int(input("Enter an integer from 10 to 50: "))
while number < 10 or number > 50:
    print("Number must be from 10 to 50.")
    number = int(input("Enter an integer from 10 to 50: "))
if number % 2 == 0:
    print(number, "is even.")
else:
    print(number, "is odd.")

## Problem 12


# Problem 12: Deposit Validation
balance = 2000
deposit = float(input("Enter a deposit amount greater than 0: "))
while deposit <= 0:
    print("Deposit must be greater than 0.")
    deposit = float(input("Enter a deposit amount greater than 0: "))
balance = balance + deposit
print("New balance: ₹", balance)


## Problem 13


# Problem 13: Integer Between 1 and 100
number = int(input("Enter an integer from 1 to 100: "))
while number < 1 or number > 100:
    print("Invalid number. Enter a value from 1 to 100.")
    number = int(input("Enter an integer from 1 to 100: "))
print("Accepted number:", number)


## Problem 14


# Problem 14: Marks and Result
marks = int(input("Enter marks from 0 to 100: "))
while marks < 0 or marks > 100:
    print("Invalid marks. Enter a value from 0 to 100.")
    marks = int(input("Enter marks from 0 to 100: "))
if marks >= 75:
    print("Distinction")
elif marks >= 60:
    print("First Class")
elif marks >= 35:
    print("Pass")
else:
    print("Fail")


## Problem 15


# Problem 15: Username and Password Validation
valid_details = False
while not valid_details:
    username = input("Enter a username: ").strip()
    password = input("Enter a password: ")
    username_valid = len(username) >= 5 and " " not in username
    password_valid = len(password.strip()) >= 8
    if username_valid and password_valid:
        valid_details = True
    else:
        print("Username or password is invalid. Please try again.")
print("Username and password accepted.")


## Problem 16


# Problem 16: Calculator Input Validation
first = float(input("Enter the first number: "))
second = float(input("Enter the second number: "))
operator = input("Enter an operator (+, -, *, /): ")
while operator not in ["+", "-", "*", "/"]:
    print("Invalid operator.")
    operator = input("Enter an operator (+, -, *, /): ")
while operator == "/" and second == 0:
    print("Cannot divide by zero. Enter a different second number.")
    second = float(input("Enter the second number: "))
if operator == "+":
    result = first + second
elif operator == "-":
    result = first - second
elif operator == "*":
    result = first * second
else:
    result = first / second
print("Result:", result)


## Problem 17

# Problem 17: Banking Menu
balance = 10000
choice = 0
while choice != 4:
    print("\n1. Check balance")
    print("2. Deposit money")
    print("3. Withdraw money")
    print("4. Exit")
    choice = int(input("Choose an option (1-4): "))
    while choice < 1 or choice > 4:
        print("Invalid choice.")
        choice = int(input("Choose an option (1-4): "))
    if choice == 1:
        print("Balance: ₹", balance)
    elif choice == 2:
        deposit = float(input("Enter deposit amount: "))
        while deposit <= 0:
            print("Deposit must be greater than 0.")
            deposit = float(input("Enter deposit amount: "))
        balance = balance + deposit
        print("Deposit complete. New balance: ₹", balance)
    elif choice == 3:
        withdrawal = float(input("Enter withdrawal amount: "))
        while withdrawal <= 0 or withdrawal > balance:
            print("Enter an amount greater than 0 and no more than your balance.")
            withdrawal = float(input("Enter withdrawal amount: "))
        balance = balance - withdrawal
        print("Withdrawal complete. New balance: ₹", balance)
    else:
        print("Goodbye.")


## Problem 18


# Problem 18: Validate Month and Day
month = int(input("Enter a month number (1-12): "))
day = int(input("Enter a day number (1-31): "))
while month < 1 or month > 12 or day < 1 or day > 31:
    print("Month must be 1-12 and day must be 1-31.")
    month = int(input("Enter a month number (1-12): "))
    day = int(input("Enter a day number (1-31): "))
print("Accepted month and day:", month, day)


## Problem 19


# Problem 19: Product Quantity and Price
quantity = int(input("Enter a positive whole-number quantity: "))
while quantity <= 0:
    print("Quantity must be a positive integer.")
    quantity = int(input("Enter a positive whole-number quantity: "))
price = float(input("Enter a unit price greater than 0: "))
while price <= 0:
    print("Price must be greater than 0.")
    price = float(input("Enter a unit price greater than 0: "))
total = quantity * price
print("Total cost: ₹", total)


## Problem 20


# Problem 20: Safe Average Calculator
count = int(input("How many numbers will you enter? (1-20): "))
while count < 1 or count > 20:
    print("Enter a count from 1 to 20.")
    count = int(input("How many numbers will you enter? (1-20): "))
total = 0
number_index = 1
while number_index <= count:
    value = float(input("Enter number " + str(number_index) + ": "))
    total = total + value
    number_index = number_index + 1
average = total / count
print("Average:", average)


## Problem 21


# Problem 21: Stronger Password Rules
password = input("Create a password: ")
while (len(password) < 8 or
       not any(character.isupper() for character in password) or
       not any(character.islower() for character in password) or
       not any(character.isdigit() for character in password) or
       any(character.isspace() for character in password)):
    print("Rules not satisfied:")
    if len(password) < 8:
        print("- Use at least 8 characters.")
    if not any(character.isupper() for character in password):
        print("- Add an uppercase letter.")
    if not any(character.islower() for character in password):
        print("- Add a lowercase letter.")
    if not any(character.isdigit() for character in password):
        print("- Add a number.")
    if any(character.isspace() for character in password):
        print("- Do not use spaces or other whitespace.")
    password = input("Try another password: ")
print("Password accepted.")


## Problem 22

# Problem 22: Input Validation Without break
number = 0
while number < 1 or number > 10:
    number = int(input("Enter an integer from 1 to 10: "))
    if number < 1 or number > 10:
        print("Invalid number. Try again.")
print("Accepted number:", number)


## Problem 23


# Problem 23: Three Valid Scores
score1 = int(input("Enter score 1 (0-100): "))
while score1 < 0 or score1 > 100:
    print("Score must be from 0 to 100.")
    score1 = int(input("Enter score 1 (0-100): "))
score2 = int(input("Enter score 2 (0-100): "))
while score2 < 0 or score2 > 100:
    print("Score must be from 0 to 100.")
    score2 = int(input("Enter score 2 (0-100): "))
score3 = int(input("Enter score 3 (0-100): "))
while score3 < 0 or score3 > 100:
    print("Score must be from 0 to 100.")
    score3 = int(input("Enter score 3 (0-100): "))
total = score1 + score2 + score3
average = total / 3
print("Total:", total)
print("Average:", average)


## Problem 24


# Problem 24: ATM Withdrawal With Denomination Rules
balance = 10000
amount = int(input("Enter withdrawal amount (multiple of ₹100): "))
while amount <= 0 or amount > balance or amount % 100 != 0:
    print("Amount must be positive, within your balance, and a multiple of ₹100.")
    amount = int(input("Enter withdrawal amount (multiple of ₹100): "))
balance = balance - amount
print("Amount withdrawn: ₹", amount)
print("Remaining balance: ₹", balance)

