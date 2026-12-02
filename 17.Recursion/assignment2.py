def even_sum(n):
    if n == 0:
        return 0

    digit = (n // 10) % 10

    if n >= 10:
        return digit + even_sum(n // 100)
    else:
        return 0

print(even_sum(583246))







# -------Q-2-----

def reverse(n, rev=0):
    if n == 0:
        return rev

    return reverse(n//10, rev*10 + n%10)


print(reverse(4827))


# -----Q-3------

def pallindrome(s):
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return pallindrome(s[1:-1])

print(pallindrome("racecar"))




