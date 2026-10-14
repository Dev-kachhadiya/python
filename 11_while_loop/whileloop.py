count = 0
while count < 5:
    print("Hello")
    count += 1

# 2
number = 0
while number < 10:
    print(number)
    number += 1

# 3
number = 1
while number <= 10:
    print(number)
    number += 1

# 4
number = 5
while number <= 50:
    print(number)
    number += 5

# 5
number = 2
while number <= 20:
    print(number)
    number += 2

# 6
number = 2
while number <= 20:
    print(number)
    number += 2

# 7
number = 1
while number <= 19:
    print(number)
    number += 2

# 8
number = 3
while number <= 18:
    print(number)
    number += 3

# 9
number = 20
while number >= 2:
    print(number)
    number -= 2

# 10
n = int(input("Enter a positive integer: "))
if n > 0:
    number = 1
    while number <= n:
        print(number)
        number += 1
else:
    print("Enter a positive integer.")

# 11
n = int(input("Enter n: "))
number = 1
while number <= n:
    if number % 2 == 0:
        print(number)
    number += 1

# 12
n = int(input("Enter n: "))
number = 1
while number <= n:
    if number % 2 != 0:
        print(number)
    number += 1

# 13
n = int(input("Enter n: "))
number = 1
while number <= n:
    if number % 3 == 0:
        print(number)
    number += 1

# 14
n = int(input("Enter n: "))
number = 1
while number <= n:
    if number % 2 == 0 and number % 3 == 0:
        print(number)
    number += 1
# 15
n = int(input("Enter n: "))
even_count = 0
number = 1
while number <= n:
    if number % 2 == 0:
        even_count += 1
    number += 1
print("Number of even numbers:", even_count)

# 16
n = int(input("Enter n: "))
total = 0
number = 1
while number <= n:
    total += number
    number += 1
print("Sum:", total)

# 17
n = int(input("Enter n: "))
total = 0
number = 1
while number <= n:
    if number % 2 == 0:
        total += number
    number += 1
print("Sum of even numbers:", total)

# 18
n = int(input("Enter n: "))
total = 0
number = 1
while number <= n:
    if number % 2 != 0:
        total += number
    number += 1
print("Sum of odd numbers:", total)

# 19
number = int(input("Enter a number: "))
multiplier = 1
while multiplier <= 10:
    print(number, "x", multiplier, "=", number * multiplier)
    multiplier += 1

# 20
n = int(input("Enter n: "))
product = 1
number = 1
while number <= n:
    product *= number
    number += 1
print("Product:", product)

# 21
text = input("Enter a string: ")
index = 0
while index < len(text):
    print(text[index])
    index += 1

# 22
text = input("Enter a string: ")
index = 0
while index < len(text):
    print(text[index], end="")
    index += 1
print()

# 23
text = input("Enter a string: ")
count = 0
index = 0
while index < len(text):
    count += 1
    index += 1
print("Number of characters:", count)

# 24
text = input("Enter a string: ")
count = 0
index = 0
while index < len(text):
    if text[index] == "a":
        count += 1
    index += 1
print("Number of a characters:", count)

# 25
text = input("Enter a string: ")
uppercase_count = 0
index = 0
while index < len(text):
    character = text[index]
    if character >= "A" and character <= "Z":
        uppercase_count += 1
    index += 1
print("Number of uppercase letters:", uppercase_count)

# 26
row = 0
while row < 3:
    column = 0
    while column < 4:
        print("*", end="")
        column += 1
    print()
    row += 1

# 27
row = 0
while row < 4:
    column = 0
    while column < 5:
        print("*", end="")
        column += 1
    print()
    row += 1

    # 28
    row = 1
while row <= 5:
    column = 0
    while column < row:
        print("*", end="")
        column += 1
    print()
    row += 1

    # 29
    row = 1
while row <= 5:
    number = 1
    while number <= row:
        print(number, end="")
        number += 1
    print()
    row += 1

    # 30
    
row = 1
while row <= 5:
    column = 1
    while column <= 5:
        print(row * column, end="\t")
        column += 1
    print()
    row += 1