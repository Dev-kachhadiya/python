# ---------Q-1-------

#  

# 2
# 1
# Stop
# 1
# 2


# ---------Q-2-------

# def total(n):
#     if n == 0:
#         return 0

#     return n + total(n - 1)

# Base case is 
#     if n == 0:
#     return 0

# beacuse when the if conditionn gets  True ir returns and then it stops the further  recursive calls . 


# ---------Q-3-------

# def count(n):
#     if n == 0:
#         return

#     count(n + 1)

# In this case the Recursive case condition is incorrect so it will make infinite loop that's why the base case does not get True .

 
# ---------Q-4-------

# def answer(n):
#     if n == 0:
#         return 0

#     return n + answer(n - 1)

# print(answer(3))

# write return then only i will go back and add all the cases values.

# Answer == 6

# cases :
#   3 + answer(2) == 6
#   2 + answer(1) == 3
#   1 + answer(0) == 1
#   return 0      == 0


# ---------Q-5-------


# def count(n):
#    if n == 0:
#       print("Done")
#       return

#    print(n)
#    count(n-1)

# count(3)


# ---------Q-6-------

# def count(n):
#    if n == 0:
#       print("Done")
#       return

#    count(n-1)
#    print(n)

# count(3)


# ---------Q-7-------

# def sum_to(n):
#     if n == 0:
#         return 0

#     return n + sum_to(n - 1)

# print(sum_to(5))  # 15
# print(sum_to(0))  # 0

# --------Q-8---------



# def factorial(n):
#     if n == 0:
#         return 1

#     return n * factorial (n - 1)

# print(factorial(5))  # 120
# print(factorial(0))  # 1


# -----Q-9-----

# def digit_sum(n):
#     if n < 10:
#         return n

#     return (n % 10 + digit_sum(n // 10))

# print(digit_sum(583))  # 16
# print(digit_sum(7))    # 7
# print(digit_sum(0))    # 0


# -----Q-10-----

# def power(a, n):
#     if n == 0:
#         return 1

#     return a * power(a, n - 1)

# print(power(2, 5))  # 32
# print(power(9, 0))  # 1
# print(power(3, 1))  # 3


# -----Q-11-----

# import re


# def count_digits(n):
#     if n<10 and n>0:
#         return 1

#     return(1 + count_digits(n//10))

# print(count_digits(5382))  #4
# print(count_digits(6))     #1
# print(count_digits(0))     #1



# ----Q-12--------


# def reverse_text(text):
#     if text == "":
#         return text

#     return text[-1] + reverse_text(text[:-1])

# print(reverse_text("cat"))       #"tac"
# print(reverse_text("a"))         #"a"
# print(reverse_text(""))         #""

           
# -------Q-13---------

# def fibonacci(n):
#     if n == 0:
#         return 0
#     if n == 1:
#         return 1

#     return fibonacci(n-1) + fibonacci(n-2)

# print(fibonacci(0))  # 0
# print(fibonacci(1))  # 1
# print(fibonacci(6))  # 8

# fibonacci(3)


# -------Q-14--------

def max_digit(n):
    if n < 10:
        return n 

    last_digit = n%10
    remaining_number = max_digit(n//10)

    if last_digit > remaining_number:
        return last_digit
    return  remaining_number

print(max_digit(4729))  # 9
print(max_digit(555))   # 5
print(max_digit(0))     # 0

# --------Q-15-----------

# def mystery(n):
#     if n <= 1:
#         return n

#     return mystery(n - 1) + mystery(n - 2)

# mystery(4)


#----------Q-16--------

# 16. Fix the factorial 


# def factorial(n):
#     if n == 0:
#         return 1

#     return n * factorial(n - 1)

# print(factorial(0))

# --Q-17--

# 17. Make progress

# def stop_at_zero(n):
#     if n == 0:
#         return

#     return (n-1)

# stop_at_zero(n)



