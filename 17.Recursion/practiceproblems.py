# ---------Q-1-------
# What are the two main parts of a recursive function?



# A recursive function needs two important parts:

#  1.Base case — tells the function when to stop.
#  2.Recursive case — calls the function again with a smaller or simpler problem.



# --------Q-2-----------
# What can happen if a base case is missing or unreachable?




# Without a reachable base case, the function may keep calling itself until Python raises a RecursionError.


# ---------Q-3-------
# Why does return n + sum_to(n - 1) work, but n + sum_to(n - 1) alone not work?


# Because return helps the result to pass back to the function caller.


# ---------Q-4-------
# In a function, does code after a recursive call run before or after the deeper call finishes?


# Code after a recursive call runs if return keyword before recursive call is not written or else code will not run .


# -----