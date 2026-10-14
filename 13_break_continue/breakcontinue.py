# -------------------------------- orrrrrrrrrrrrrrr--------------------------------------

# str=input("Enter a name:").strip().lower()
# flag=False
# for ch in str:
#     if ch=="o" and flag==False:
#         flag=True
#         print("Found")

# if not flag:
#     print("Not Found")
    
# ------------------------------------break ------------------------------

# Q-1

# for i in range(1,11):
#     if i==6:
#         break
#     print(i)

# Q-2
# numbers=[10,20,30,40,50]
# for  num in numbers:
#     if num==30:
#         print("Found")
#         break

# Q-3
# number=int(input("Enter a Number:"))
# while number==0:
#     if number == 0:
#         break
#     number=int(input("Enter a Number:"))

# Q-4
# for i in range (1,101):
#     if i%17==0:
#         break
#     print(i)


# ------------------------------continue----------------------------------------


# Q-1
# for i in range(1,21):
#     if i%2==0:
#         continue
#     print(i)


# Q-2
# numbers=[10,-2,30,-5,40,-8]
# for num in numbers:
#     if num < 0:
#         continue
#     print(num)

# Q-3
# for i in range(1,21):
#     if i % 3 ==0:
#         continue
#     print(i)

# Q-4
# numbers=[5,12,8,21,30,7]
# for num in numbers:
#     if num < 10 :
#         continue
#     print(num)


#-------------------------------------------------Mixed-Problems----------------------------------------------------------------------------
# 1

# for i in range(1, 6):
#     if i == 2:
#         continue
#     if i == 4:
#         break
#     print(i)
# else:
#     print("Finished")


# 1 and 3


# 2

# for i in range(1, 6):
#     if i == 3:
#         continue

#     print(i)

# 1245





# 3

# for i in range(1, 6):
#     if i == 3:
#         pass

#     print(i)

# 12345





# 4

# i = 1

# while i <= 5:
#     if i == 3:
#         continue

#     print(i)
#     i += 1


# 1245




# 5

# for i in range(1, 5):
#     if i == 2:
#         pass
#     elif i == 3:
#         continue
#     elif i == 4:
#         break

#     print(i)

# 12





# 6

# for i in range(1, 6):
#     if i == 3:
#         break
# else:
#     print("Done")

# 1 2 and done





# 7

# for i in range(1, 6):
#     if i == 3:
#         continue
# else:
#     print("Done")

# 1245 and done



# -----------------------------------Challenge Problems-------------------------------------------------------------
# 1

# while True:

#     number = int(input("Enter a Number:"))

#     if number>0:
#         print(number)
#     if number < 0:
#         continue
#     if number == 0:
#         break



# 2

# numbers = [12, 5, -4, 18, 0, 25, 30]


# for number in numbers :
#     if number < 0:
#         continue
#     if number ==  0:
#         break
#     if number > 0:
#         print(number)
# else:
#     print("Target not found")

# 3

# numbers = [12, 5, -4, 18, 0, 25, 30]
# target = 0

# for number in  numbers:
#     if number == target :
#         print("Found")
#         break
# else:
#     print("Nuber not found")

