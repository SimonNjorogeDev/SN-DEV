# Function Scope in Python
# Scope is the part of a program where a variable can be seen and used.
# A function creates its own scope, so a variable made inside a function normally exists only there


# 1. Local Scope.
# A variable assigned inside a function is local. It is created when the function runs and is no longer accessible after it returns
def greet():
    message = "Welcome to Python Crash Course" # local variable

greet() # Welcome to Python Crash Course
# print(message) # NameError: name 'message' is not defined


# 2. Global Scope.
# A variable assigned outside all functions is global and functions can read and use it.
language = "Python" # global. It is created outside the function
def show():
    print(language)

show()

# If you assign the same name inside a function, you create a new local variable and global variable remains unchanged
age = 24 # gloabal variable 
def change():
    age = 26 # new local age
    print(age)

change()
print(age)


# The global keyword in python
# Use the global keyword when a function needs to reassign a global variable.
count = 0
def increment():
    global count
    count += 1

increment()
increment()
print(count) # 2


# Nonlocal Keyword 
# The  nonlocal keyword id used to work with varaibkes inside nested functions
# Then nonlocal keyword maked the variable belong to the outer function
def outer_func():
    name = "Jane"
    def inner_func():
        nonlocal name
        name = "Robert"
    inner_func()
    return name

print(outer_func())


# The LEGB Rule 
# Python follows the LEGB rule when lookin up variables, and searches them in this order:
"""
    Local - Inside the current function
    Enclosing - Inside enclosing functions(from inner to outer)
    Global - At the top level of the module
    Built-in - In python's built-in namespace
"""

# Example to undrstand the LEGB rule:
x = "global"

def outer():
    x = "enclosing"
    def inner():
        x = "local"
        print(f"Inner: {x}")
    inner()
    print(f"Outer: {x}")

outer()
print(f"Global: {x}")
