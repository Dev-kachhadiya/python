choice = int(input("""Enter the food items:
                     1.Pizza
                     2.Burger
                     3.Pasta
                     4.Sandwich:"""))

match choice:
    case 1 :
        print("Pizza")
    case 2 :
        print("Burger")
    case 3:
        print("Pasta")
    case 4:
        print("Sandwich")
    case _:
        print("Invalid")


# 2

# menu = 3

# match menu:
#     case 1:
#         print("Wi-Fi")
#     case 2:
#         print("Bluetooth")
#     case 3:
#         print("Mobile Data")
#     case 4:
#         print("Airplane Mode")
#     case 5:
#         print("Exit")
#     case _:
#         print("Invalid")

# 3
# menu = 2

# match menu:
#     case 1 :
#         print("Check Balance")
#     case 2:
#         print("Withdraw Money")
#     case 3:
#         print("Deposit Money")
#     case 4:
#         print("Change Pin")
#     case 5:
#         print("Exit")
#     case _:
#         ("Invalid")


# 4
# menu = "red"

# match menu:
#     case "red":
#         print("Stop")
#     case "yellow":
#         print("Wait")
#     case "green":
#         print("Wait")
#     case _:
#         print("Invalid signal")



# #Q5]
# numb = 1
# while numb != 5:

#     print("\t1 ==> View Profile\n\t2 ==> View Courses \n\t3 ==> View Marks\n\t4 ==> View Attendance\n\t5 ==> Logout")

#     numb = int(input("Enter your choice: "))

#     match numb:
#         case 1:
#             print("Your Profile:")
#         case 2:
#             print("Courses:")
#         case 3:
#             print("Your Marks:")
#         case 4:
#             print("Your Attendance")
#         case 5:
#             print("Logged Out")
#         case _ :
#             print("Invalid Input")

# #Q6]

# print("\t1 ==> Electronics \n\t2 ==> Clothing\n\t3 ==> Books\n\t4 ==> Grocery\n\t5 ==> Exit")
# numb = int(input("Enter your choice: "))

# match numb:
#     case 1:
#         print("Electronics")
#     case 2:
#         print("Clothing")
#     case 3:
#         print("Books")
#     case 4:
#         print("Grocery")
#     case 5:
#         print("Exited!")

# #Q7]
# numb = 1
# while numb != 6:

#     print("\t1 ==>Account Balance\n\t2 ==> Mini Statement \n\t3 ==> Fund Transfer\n\t4 ==> Bill Payment\n\t5 ==> Customer Support\n\t6 ==> Exit")

#     numb = int(input("Enter your choice: "))

#     match numb:
#         case 1:
#             print("Balance:")
#         case 2:
#             print("Mini Statement:")
#         case 3:
#             print("Fund Transfer:")
#         case 4:
#             print("Bill Payments")
#         case 5:
#             print("Customer Support")
#         case 6:
#             print("Exited!")
#         case _ :
#             print("Invalid Input")

# #Q8]
# numb = 1
# while numb != 5:

#     print("\t1 ==> Morning Show\n\t2 ==> Afternoon Show \n\t3 ==> Evening Show\n\t4 ==> Nigth Show\n\t5 ==> Exit")

#     numb = int(input("Enter your choice: "))

#     match numb:
#         case 1:
#             print("Morning Show Details are as follows:")
#         case 2:
#             print("Afternoon Show Details are as follows:")
#         case 3:
#             print("Evening Show Details are as follows:")
#         case 4:
#             print("Night Show Details are as follows:")
#         case 5:
#             print("Exited!")
#         case _ :
#             print("Invalid Input")

# #Q9]

# print("\t1 ==> Sunny \n\t2 ==> Rainy\n\t3 ==> Cloudy\n\t4 ==> Snowy")
# numb = int(input("Enter your Weather: "))

# match numb:
#     case 1:
#         print("Wear Sunglasses")
#     case 2:
#         print("Carry an Umbrella")
#     case 3:
#         print("Weather may Change")
#     case 4:
#         print("Wear warm clothes")
#     case _:
#         print("Unkown Weather")

# #Q10]

# print("\t1 ==> UPI \n\t2 ==> Card\n\t3 ==> Cash\n\t4 ==> Wallet")
# numb = int(input("Enter your Payment method: "))

# match numb:
#     case 1:
#         print("UPI Payment selected")
#     case 2:
#         print("Card Payment selected")
#     case 3:
#         print("Cash Payment selected")
#     case 4:
#         print("Wallet Payment selected")
#     case _:
#         print("Invalid Payment method ")

# #Q11]

# print("\t1 ==> pdf -> Document \n\t2 ==> jpg -> Image\n\t3 ==> png -> Image\n\t4 ==> mp3 -> Audio\n\t5 ==> mp4 -> Video")
# numb = int(input("Enter Extension: "))

# match numb:
#     case 1:
#         print("Document File")
#     case 2:
#         print("Image File")
#     case 3:
#         print("Image File")
#     case 4:
#         print("Audio File")
#     case 5:
#         print("Video File")
#     case _:
#         print("Unknown File Type")

# #Q12]

# print("\t1 ==> Admin \n\t2 ==> Teacher\n\t3 ==> Student\n\t4 ==> Guest")
# numb = int(input("Enter your role: "))

# match numb:
#     case 1:
#         print("Full Access")
#     case 2:
#         print("Teacher Dashboard")
#     case 3:
#         print("Student Dashboard")
#     case 4:
#         print("Limited Access")
#     case _:
#         print("Unkown Role")

#Q13]

# day_number=int(input("Enter the Day Number: "))

# match day_number:
#     case 1 | 2 | 3 | 4 | 5 :
#         print("Weekday")
#     case 6 | 7 :
#         print("Weekend")
#     case _ :
#         print("Invalid Day")

# #Q14]

# print("\t1 ==> Low \n\t2 ==> Medium\n\t3 ==> High\n\t4 ==> Critical")
# numb = int(input("Enter priority number: "))

# match numb:
#     case 1 | 2:
#         print("Normal")
#     case 3 | 4:
#         print("Urgent")
#     case _:
#         print("Unkown Priority number")

#Q15]

print("\t1 ==> Bronze \n\t2 ==> Silver\n\t3 ==> Gold\n\t4 ==> Platinium")
numb = int(input("Enter Your Membership Level: "))

match numb:
    case 1 | 2:
        print("Basic Membership")
    case 3 | 4:
        print("Premium Membership")
    case _:
        print("Unkown Membership Level")