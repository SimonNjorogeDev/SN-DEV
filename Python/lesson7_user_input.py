# The programs tha we write usually require some input from the user. This is where the input() function comes in.
# input() prompts user for some input and you can store the user input in some variable for you to work with it
"""message = input("Enter some message or anything and i will display it:")
print(message)"""

# Writing Clear prompts
"""name = input("Enter your username:")
print("\nYour username is " + name)"""

# By default input() returns text even if you enter a number in the prompt.
# To convert the text to a number, you use int(input()) 
"""age = int(input("Please enter your age:"))
if age >=18 and age<=120:
    print("\nYou are eligible to vote")
    print("Have you registered as a voter?")
else:
    print("You are still a minor")"""

# Using modulus operator with number input
# Modulus operator returns the remainder.
# If dividing a number by 2, the remainder is zero, that number is even otherwise it is odd
"""number = int(input("Enter a number and i will tell you if it is even or odd: "))
if number % 2 == 0:
    print("\nThe number entered is even")
else:
    print("The number entred is odd")"""


# Simple grade calculator
print("=================================")
print("Enter the student marks below:")
english = int(input("English: "))
math = int(input("Mathematics: "))
science = int(input("Science: "))
history = int(input("History:"))
geography = int(input("Geography: "))

mean_average = (english+math+science+history+geography)/5
print(f"The Mean Average of the Student is: {mean_average}")
print("=================================")
