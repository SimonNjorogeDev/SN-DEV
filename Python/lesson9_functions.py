# A function is a reusable block of code that does a specific task
# Instead of writing the same line of code in repeatedly of the same program, we can define a function,
# and call it whenever we need it using its name followed by parenthese.

# 1. Function definition
# in python, a function is defined using the def key word, followed by the function name and parentheses
def my_function():
    print("I am a function")
my_function()


# Function names follow the same naming rules and conventions as the variables in python
""""
    # Function name must start with a letter or under_score
    # Function name can only contain letters, numbers and underscores
    # Function names are case sensitive (myFunction and myfunction are different)
    # It is a good practice to use descriptive names that expalin what the function does
"""


# 2. Return Values in Functions
# A function can send data back to the code that called them using the return statement
def get_greeting():
    return "Hello world"
message = get_greeting()
print(message)
print(get_greeting()) # same out put as the ptint statement above


# 3. The pass statement
# Function definitions cannot be empty. If you need to create a function placeholder without any code, use pass statement
def my_function():
    pass # allows you to define the structure first and implement details later


# 4. Python Function Arguments and Parameters 
# Parameter is the variable listed inside the parentheses in the function definition eg name in example below
# Argument is the actual value that is sent to the function when it is called eg "Jane"
def my_function(name): 
    print(f"Hello {name}")

my_function("Jane")

# By default,  a function must be called with the corrrect number of arguments.
# if a function expects two arguments, you must call it with exactly two arguments.
def my_function(first_name,last_name):
    print(f"Hello {first_name} {last_name}")

my_function("Jane","Doe") # if you call the function with the wrong number of arguments, you will get an error


# 5. Default Parameter Values
# You can assign default values to parameters. If the function is called without an argument, it uses the default parameters
def my_function(name = "friend"):
    print(f"Hello {name} how is your coding journey")

my_function("Mary")
my_function("Jane")
my_function() # No argument is provided so it uses the default value.

def my_function(country = "Kenya"):
    print(f"\nI am from {country} and I am happy to see you")

my_function("USA")
my_function("China")
my_function() # no argument is provided so it uses the default value of the country parameter
my_function("Brazil")


# 6. Keyword Arguments
# You can send arguments with the key = value syntax
def my_function(animal, name):
    print(f"I have a {animal}")
    print(f"My {animal}'s name is {name}")

my_function(animal = "dog", name = "Bob") 
my_function(name = "Buddy", animal = "rabbit")
# This way, the order of the arguments does not matter


# 7. Positional Arguments
# When you call a function with arguments without using keywords, they are called positional arguments
# Positional arguments must be in the correct order
def my_function(animal, name):
   print(f"I have a {animal}")
   print(f"My {animal}'s name is {name}")

my_function("dog", "Buddy") # switching the order changes the result meaning

# You can mix Postional and Keyword Arguments in a function call. However, positional arguments must come before the keyword arguments
def my_pet(animal, name, age):
    print(f"I have a {animal}, he is {age} years old and his name is {name}")

my_pet("parrot", age = 2, name = "Charlie")


# 8. Passing Different Data Types:
# You can send any data type as an argument to a function( dtring, number, list, dictionary).
# a. Sending list as an argument:
# Example function
def my_function(fruits):
    for fruit in fruits:
        print(fruit)

my_fruits = ["Banana", "Apple","Mango"]
my_function(my_fruits)

# Another example on Passing lists as arguments in python
def greet_user(names):
    """Print a simple greeting to each user in the list"""
    for name in names:
        msg = f"Hello {name.title()}"
        print(msg)
usernames = ["hannah","tyron","margret"]
greet_user(usernames)

# b. Sending a dictionary as an argument:
# An example on passing a dictionary as an argument
def my_function(user):
    print(f"\nName: {user["name"]}")
    print(f"Age: {user["age"]}")

user1 = {"name": "Esther", "age": 25}
my_function(user1)

# Another example on  passing a dictionary
def build_person(first_name, last_name):
    """Return a dictionary of information about a person"""
    person = {"first": first_name, "last": last_name}
    return person

musician = build_person("Vybz", "Kartel")
print(musician)


# 8. Return Values in Functions
# Functions can return values using the return statement
def calculate_sum(x, y):
    return x + y
result = calculate_sum(20,35)
print(result)

# You can return different data types
# a. Returning a list:
def my_function():
    return ["C++","Python","Javascript","Rust"]

p_languages = my_function()
print(p_languages)

# b. Returning a tuple:
def my_function():
    return (10,30)

x,y = my_function() # store the output of the function when it is called 
print("x:", x)
print("y:", y)