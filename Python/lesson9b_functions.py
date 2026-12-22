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


# Another example:
def make_pizza(*toppings):
    """Summarize the pizza we are about to make"""
    print("\nMaking pizza using the following toppings:")
    for topping in toppings:
        print(f"- {topping}")

make_pizza("mushrooms","green pepper","extra cheese")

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


# Mixing positional and arbtrary arguments
# Make sure the parameter that accepts aribtrary number of arguments is placed last in function definition.
def make_pizza(size, *toppings):
    print(f"\nMaking a {size} pizza with the following toppings:")
    for topping in toppings:
        print(f"- {topping}")

make_pizza("small", "pepperoni")
make_pizza("large","mushroom","green pepper","extra cheese")

# 2. Arbitrary Keyword Arguments - **kwargs
# **kwargs allows the function to receive any number of key-value pairs
# This way, the function will receive a dictionary of arguments and can access the items accordingly
def build_profile(first, last, **user_info):
    """Build a dictionary containing everything we know about a user"""
    user_info["first_name"] = first
    user_info["last_name"] = last
    return user_info

user_profile = build_profile("albert","einstein",location = "princeton", field = "physics")
print(user_profile)


# Combining *args and **kwargs
# You can combine both *args and **kwargs in the same function but the order must be (regular parameter, *args, **kwargs)
def user_info(title, *args, **kwargs):
    print(f"\nTitle: {title}")
    print(f"Positional Arguments: {args}")
    print(f"Keyword Arguments: {kwargs}")

user_info("User Info","Emily","Tobias", age = 25, city = "Ohio")


# Unpacking Arguments:
# a. Unpacking Lists with *
def unpack_list(a,b,c):
    """A function for unpacking a list into arguments using * """
    return a + b + c

numbers = [10,20,30]
result = unpack_list(*numbers) # same as: unpack_list(10,20,30)
print(result)


# b. Unpacking a Dictionary with **
def unpack_dict(f_name, l_name):
    """A function to unpack a dictionary using ** """
    print(f"\nHello, {f_name} {l_name}.")

person = {"f_name": "Albert", "l_name": "Einstein"}
unpack_dict(**person) # same as unpack_dict("f_name": "Albert", "l_name": "Einstein")
