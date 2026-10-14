# for i in range(1, 11):
#     for j in range(1, 11):
#         print(i * j, end="\t")
#     print()

# i=2
# while i<= 20:
#     print(i)
#     i+=2


# i=10
# while i>=1:
#     print(i)
#     i-=1

# Q-2
# i=0
# while i<=9:
#     print(i)
#     i+=1

# Q-3
# i=1
# while i<=10:
#     print(i)
#     i+=1


# Q-4
# i=10
# while i>=1:
#     print(i)
#     i-=1

# Q-5
i=5
# while i<=50:
#     print(i)
#     i+=1

# Q-6
# i=2
# while i<=20:
#     print(i)
#     i+=2

# Q-7
# i=1
# while i<=19:
#     print(i)
#     i+=2

# Q-8
# i=3
# while i<=18:
#     print(i)
#     i+=3

# Q-9
# i=20
# while i>=2:
#     print(i)
#     i-=2

# Q-10
# i=int(input("Entetr a Number:"))
# while i<=9:
#     print(i)
#     i+=1




# 28-09-2026

# number=int(input("Enter a number:"))
# while number != 0:
#     print("Enterred Number:",number)
#     number=int(input("Enter a number:"))
# print("Loop Ended")


# number=int(input("Enter a number:"))
# total = 0

# while number != 0:
#     total= total + number
#     number=int(input("Enter a number:"))
#     print(total)


# print("Sum:",total)


# str1=str(input("Enter a name:"))
# rstr = ""
# i=len(str1) - 1
# while i >= 0:
#     rstr += str1[i]
#     i -= 1
# if str1 == rstr:
#     print("palindrom")
# else:
#     print("Not  a Palindrom")    


#  29-09-2026   Palindrome


# str=str(input("Enter a name:"))
# flag=True
# i=0
# j=len(str)-1
# while i < j:
#     if str[i] == str[j]:
#         i+=1
#         j-=1
#     else:
#         flag = False
#         i=j
# if  flag:
#     print("Palindrome")
# else:
#     print("Not a Palindrome")




# number = 472

# while number > 0:
#     digit = number % 10
#     print(digit)
#     number = number // 10





number =int(input("Enter a Number"))

total=0

while number > 0:
    digit=number % 10
    total=total + digit
    number= number //10
print("Sum", total)




