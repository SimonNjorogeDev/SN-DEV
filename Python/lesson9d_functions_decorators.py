import functools

# A decorator is a function that takes another function as innput and returns a new function.
# Decorators let's you add extra behaviour to a function, without changing the function code.
# You define a decorator first, then apply it with @decorator_name above the function

def changecase(func):
    """A decorator that changes the case of another function"""
    def innerfunc():
        return func().upper()
    return innerfunc

@changecase # to use the decorator function
def decoratedfunc():
    return "Hello Sally"

print(decoratedfunc())


@changecase
def decoratedfunc2():
    return "I am good"

print(decoratedfunc2())


# Adding multiple decorator dunctions
def addgreeting(func):
    def myinnerfunc():
        return f"Hello {func()}, have a good day"
    return myinnerfunc

@changecase
@addgreeting
def myfunction():
    return "Tobias"

print(myfunction())


# Normally, a function name can be returned with the __name__ attribute
# But when a function is decorated, the metadata of the origninal function is lost.
def greet():
    return "Good Morning"

print(greet.__name__) # greet

@changecase
def sayhello():
    return "Hello Programmer Welcome back."

print(sayhello.__name__) # you get innerfunc not sayhello which is the name of the function
# To fix this, python has a built-in function called functools.wraps that can be used to preserve the original function's name and docstring
# import functools module to use the function
def lowercase(func):
    """Using the functools.wraps from functools module to preserve function metadata """
    @functools.wraps(func)
    def innerfunc():
        return func().lower()
    return innerfunc


@lowercase
def sayhi():
    return "Hi Developer, nice to have you back"

print(sayhi.__name__) # Output: sayhi