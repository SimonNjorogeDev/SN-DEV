# Python *args and **kwargs
# By default, a function must be calles with the correct number of arguments
# However sometimes you may not know how many arguments that will be passed
# *args and **kwargs allow functions to accept a unknown number of arguments

# 1. Aribtrary Arguments - *args
# if you don't know how many arguments will be passed into your function, add a * before the parameter name
# This way, the function will receive a tuple of arguments and can access the items accordingly

def my_function(*units):
    print(f"I have the following units this semester: {units}.")

my_function("Web Application Development","Design and Analysis of Algorithms","Probability and Statistics 2","Software Engineering")

# *args allows a function to receive any number of positional arguments
# inside the function, args becomes atuple containing all passed arguments
# To access each element in a tuple, we can use their index[].
def my_function(*args):
    print("\nType:", type(args))
    print("First argument:", args[0])
    print("Second argument:", args[1])
    print("All arguments:", args)

my_function("Basketball", "Volleyball", "Rugby","Football","Tennis")
print("================================")

# Using *args with Regular Arguments
# A regular parameter is  the default kind of parameter (positional or keyword parameter) in python function which youdefine by simply naming it with nospecial characters like *, **, or /
# Example below showing two regular arguments
def greet(name, greeting): # name and greeting are regular parameters
    print(f"{greeting}, {name}")

greet("Amina", "Hello") # by position, order matters
greet(name = "Grace", greeting = "Hello ") # by keyword
greet("John", greeting = "Good Evening ") # mixed
greet(greeting = "Good Morning", name = "Mark") # by keyword order doesn't matter


# sample example where we apply *args.
# A function that calculates the sum of any number of values
def calc_sum(*numbers):
    total = 0
    for num in numbers:
        total += num
    return total

print(calc_sum(1,2,4,5,6))
print(calc_sum(10,20,30,40,50,60))
print(calc_sum(5))

# A function that finds the maximum value
def max_function(*numbers):
    if len(numbers) == 0:
        return None
    max_number = numbers[0] # setting th first value or number as the maximum number
    for number in numbers:
        if number > max_number:
            max_number = number
    return max_number

print(max_function(3,7,4,9,0,6,10,32,56,87,45,95,34))



# 2. Arbitrary Keyword Arguments - **kwargs
