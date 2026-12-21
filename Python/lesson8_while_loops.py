# while loop is one of the two promitive loops of python
# while loop executes a set of statements as long as the condition is true
# the basic syntax of while loop is:
"""
while condition:
      #statements to execute
      # increment or decrement

"""
# example:
number = 1
while number <= 10:
      print(f"The current number is: {number}")
      number += 1# when you remove this statement which is the increment, the loop will run forever.

# removing all instances of a specific value in a list 
# suppose we have a list of pets where cat is repeated multiple time and we want to remove it. We can use a while loop to do that
pets = ["dog","cat","parrot","golfish","cat","rabbit","cat"]
print("\n",pets) # Output: ['dog', 'cat', 'parrot', 'golfish', 'cat', 'rabbit', 'cat']

while "cat" in pets:
      pets.remove("cat")
print(pets) # output: ['dog', 'parrot', 'golfish', 'rabbit']

# break statement in while loop
# with the break statement, we can stop the loop or interrupt the loop even if the condition is true:
number = 1
while number < 10:
      print(f"The current number is : {number}")
      if number == 5: # exits the loop when the number is 5
            break
      number += 1

# continue statement
# with the continue statement, we can stop the current iteration or jump it and continue with the ext one
number = 0
while number < 10:
      number += 1
      if number == 5:
            continue # skips 5
      print(f"The current number is: {number}")

# using else statement with while loop
# with the else satement, we can run a block of code once  when the condition is no longer tru:
number = 1
while number <= 10:
      print(number)
      number += 1
else:
      print("Number is no longer less than 10")