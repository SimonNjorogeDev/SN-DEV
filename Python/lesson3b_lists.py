# Working With Lists

# 1. Looping through an Entire List Using For loop
cities = ["Cairo","Tokyo","New York","Paris","London","Nairobi"] # defining the list
for city in cities:
    print(city)

print("================")

# Looping is important because it helps automate reptitve tasks
for city in cities:
    print(f"I love {city.title()}. ")
    
# When you are processing data using for loop, you'll find that it is a good way to summarize an operation that was perfomed on an entire set
for city in cities:
    print(f"I love {city.title()}.")
    print(f"I am looking foward to visiting {city.title()}.\n")
print("My top holiday destinations this year")
print("=========================")

# 2. Using the range() Function: Numerical lists
# range() function make it easy to generate a series of numbers example:
for value in range(1,10):
    print(value) # prints values from 1 to 9 due to the [0] index which is the start


# 3. Using range() and  list() to make a list of Numbers
numbers = list(range(1,6))
print(numbers) # output is [1, 2, 3, 4, 5]

# Passing the a third argument to range which is the step ie. range(start,stop,step)
even_numbers = list(range(2,11,2)) # starts with value 2 and then adds 2 to that value. It adds 2 repeatedly until it reaches or passes the end value, 11
print(even_numbers) # output [2, 4, 6, 8, 10]

# printing the squares for range(1,11)
squares = [] # empty list
for value in range(1,11):
    square = value**2 # calculating the sqaures using exponent operator **
    squares.append(square) # adding the calculated square values to the variable squares which holds the list and is initially empty
print(squares)
print("=======================")

# An even shorter form of the above code is :
squares = []
for value in range(1,11):
    squares.append(value**2)
print(squares)

# 4. Simple Statistics with a List of Numbers
digits = [1,2,3,4,5,6,7,8,9,0]
print("Min digit:", min(digits))
print("Max digit:", max(digits))
print("The Sum is:", sum(digits))
print("==========================")

# 5. List Comprehensions
# A list comprehension combines the for loop and the creation of new elements into one line and automatically appends each new element
# An example from earlier but using list comprehension
squares = [value**2 for value in range(1,11)]
print("Squares with list comprehension:",squares) # output [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]


# 6. Working with part of a List
# Slicing a List: To make a slice of a list, you specify the index of the first and last elements you want to work with
# Python stops one item before the second index you specify because index start at 0, the last element given you have n elements has index n-1
players = ["ronaldo","messi","halaad","neymar"]
print(players[0:3])

# Looping through a Slice
print("Here are the first two players:")
for player in players:
    print(player.title()) # title() method is used to capitalize the first character of a word/string.
print("End of my for loop ")

# Copying a List.
my_snacks = ["Ice cream","Carrot cake","Pizza","Strawberry yorghut"]
friend_snacks = my_snacks[:]
print("My favourite snacks are:")
print(my_snacks)

print("\nMy friend's favourite snacks are:")
print(friend_snacks)