def message (n):
    if n ==0:
        return

    print("Hello")
    message(n-1)

message(3)


# ------Q-2------

def even(n):
    if n==0:
        return
    even(n-1)
    if n%2==0:
        print(n)

even(10)

# -----Q-3---------


count = 0
def sum_o(n):
    global count
    if n==0:
        print(count)
        return
    if n%2!=0:
        count += n
    sum_o(n-1)

sum_o(7)


# ------Q-4---------


def count(n,t):
    if n==0:
        return 0
    digit = n%10
    if t == digit :
        return 1+count(n//10,t)
    return count(n//10,t)

print(count(52525,5))


# --------Q-5------

def product(n):
    if n == 0:
        return 1

    return n%10 * product(n//10)

print(product(234))

# ---------Q-6---

def f_d(n):
    if n < 10:
        return n
    
    return f_d(n//10)

print(f_d(5837))

# -----Q-7--------

def check(n,t):
    if n<10:
        if n%10 == t:
            print(True)
        else:
            print(False)
        return
    
    
    check(n//10, t)

check(4826, 8)


# ----------Q-8-------

def length(str1):
    if str1 == "":
        return 0
    return 1 + length(str1.replace(str1[0],"",1))

print(length("coding"))



def length(str2):
    if str2 == "":
        return 0
    return 1 + length(str2[1:])

print(length("coding"))


# ---------Q-9-------

count = 0
def length(str1):
    global count
    if str1 == "":
        return 0
    if str1[0] in "aeiou":
        count += 1
    length(str1.replace(str1[0],"",1))
    return count
print(length("education"))

count2 = 0
def length(str2):
    global count2
    if str2 == "":
        return 0
    if str2[0] in "aeiou":
        count2 += 1
    length(str2[1:])
    return count2

print(length("coding"))


# ----------Q-10------



