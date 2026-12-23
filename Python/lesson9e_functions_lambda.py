# A lambda is a small anonymous function and it can take any number of arguments but can only have one expression
# The syntax of lambda is: lambda arguments: expression
# The expression is executed and the result is returned:

x = lambda a : a + 10
print(x(9)) # Output: 19

# it is like an alternative to writing a whole def function
def add(x):
    return x + 10

print(add(9)) # same output 19


# multiply argument a with argument b and return the result
x = lambda a, b :a * b
print(x(5,6)) # output: 30


# Lambda are best when used inside other functions as anonymous functions
def myfunc(n):
    """A function tha always dounles the number you send in"""
    return lambda a : a * n

my_doubler = myfunc(2)

print(my_doubler(11))


# Using Lambda with built-in functions like map(), filter() and sorted()
# 1. map(): The map function applies a function to every item in an iterable
numbers = [1,2,3,4,5,6,7,8]
doubled = list(map(lambda x: x * 2, numbers)) # doubles all numbers in the list
print(doubled)


# 2. filter(): The filter function creates a list of items for which a function returns True
numbers = [1,2,3,4,5,6,7,8,9]
odd_numbers = list(filter(lambda x: x % 2 != 0, numbers)) # filters out odd numbers from a list
print(odd_numbers)

# 3. sorted(): The sorted function can use a  lambda as a key for custom sorting
words = ["apple","pie","banana","cherry"]
sorted_words = sorted(words, key = lambda x: len(x)) # Sorting strings by length
print(sorted_words)