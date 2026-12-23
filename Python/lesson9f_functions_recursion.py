# Recursion is a common mathematical and programming concept where a function calls itself
# Recursion is useful however, it should be written correctly to avoid wrting a function that never terminates or uses exessive amount of space or processor power
# Python has a limit of how deep a recursion can go. The default limit is usually around 1000 recursive calls
# Every recursive function must have two parts:
"""
     a. A base case: A condition that stops the recursion
     b. A recursive case: The function calling itself with a modified argument
"""
# A simple recursive function that counts down from 5:
def countdown(n):
    if n <= 0: # base case
        print("Done")
    else:
        print(n)
        countdown(n-1) # recursive case: countdown calling itself with modified argument n-1
countdown(5)


# Finding Factorial
def factorial(n):
    if n == 0 or n == 1: #base case
        return 1
    else:
        return n * factorial(n-1) # recursive case

print(factorial(15))


# Fibonacci Sequence is a classic exapmle where each number is the sum of the two preceeding ones. The sequence start with zero and one 
# Finding the 7th number in the fibonacci sequence
def fibonacci(n):
    if n <= 1:
        return n
    else:
        return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(7)) # output: 13


# Recursion with list :
# Calculting the sum of all elements in a list
def sum_list(numbers):
    if len(numbers) == 0: # base case
        return 0
    else:
        return numbers[0] + sum_list(numbers[1:]) # recursive case

my_list = [10,20,30,40,50,60,70,80,90]
print(sum_list(my_list))

