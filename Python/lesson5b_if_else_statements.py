# if else statmeant works like the if statement only that it includes an additional else block.
# When a condition being evaluated is True, the if block gets executed. If it evaluate to False, the else block is executed

age = 17
if age >= 18:
    print("You are old enough to vote")
    print("Have you registere as a voter?")

else:
    print("Sorry, you are too young to vote.")
    print("Please register to vote as soon as you turn 18 years.")

# another example:
name = "Alice"
if name == "Alice":
    print("Hi, Alice")
else:
    print("Hello stranger")

# adding elif statement:
# elif (short for "else if") let's you check several conditions in order within a decision. Use it when there are more than two possible outcomes
# example:
mark = 86
if mark >= 80 and mark <= 100:
    print("You Scored Grade A")
elif mark >= 70 and mark <= 79:
    print("You scored Grade B")
elif mark >=60 and mark <= 69:
    print("You scored Grade C")
elif mark >= 50 and mark <= 59:
    print("You Scored Grade D")
elif mark >= 40 and mark <= 49:
    print("You Scored Grade E")
elif mark < 40:
    print("You Scored Grade F")
else:
    print("Invalid Mark")