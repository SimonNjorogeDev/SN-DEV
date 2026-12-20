# if statement is a conditional statement.
# An if statement is how a program makes a decision. 
# It checks a condition, and runs a block of code only when that condition is true. If the condition is false, the block is skipped.

# example of an if satement and its synatx
age = 18
if age >=18:
    print("You are eligible to vote.") # output "You are eligible to vote " since the condition evaluates to True. if False, nothing is printed

# Common comparison operators include: 
# Equal to ==     eg. 5==5 evaluates to true
# Not equal to != eg. 1!=2 evaluate to true
# Less than <     eg. 10<4 evaluates to false
# Greater than >  eg. 2 > 4 evaluates to false
# Less than or equal to <= eg. 4 <= 5 evaluates to true
# Greater than or equal to >= eg. 5 >= 5 evaluates to true

answer = 17
if answer != 42:
    print("\nThat is not the correct answer. Please try again")

# checking whether a value is in a list
requested_toppings = ["Mushrooms", "Onions","Pineapple"]
if "Mushrooms" in requested_toppings:
    print("\nAdding mushroom topping.")

# Checking whether a value is not in the list 
banned_users = ["andrew","carolina","david"]
user = "marie"
if user not in banned_users:
    print(f"\n{user.title()}, you can post a review if you wish.")