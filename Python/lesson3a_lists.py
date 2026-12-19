# A list is a collection of items.
# A list can contain elements of different types.
# A list in python is created using the square brackets []

cars = ["BMW","Toyota","Mercedes","Porsche","Ford","Honda","Audi","Nissan"]
print(cars)

# To access elements in a list we use the index of the item desired inside [] brackets
print("First element:",cars[0]) # indexing in python start from 0. The first element has index [0]
print("Fifth element:",cars[4]) 

# To access the last element in the list we use [-1]
print("Last element:", cars[-1])

# You can also use list elements as you would use any other variable
message = f"My first car was a {cars[1]} hilux."
print(message)
print("===============================")

# You can modify, add and remove elements in a list 
# 1. Modifying Elements in a list
motorcycles = ["Honda","Taro","Suzuki","Yamaha"]
print("Original list:",motorcycles)

# To change an element, use the name of the list followed by the index of the element you want to cahnge and then provide the new value
motorcycles[0] = "Ducati" 
print("Modified list:", motorcycles)

# 2. Adding Elements to a list
# appending elements at the end of the list using append()
motorcycles.append("Kawasaki")
print(motorcycles)

# Inserting element into a list
programming_languages = ["Python","C++","Java","Javascript"]
print("Before insertion:",programming_languages)

programming_languages.insert(0,"C") #insert "C" at the beginning; shifts every other value one position to the right.
print("After insertion:",programming_languages)
print("===============================")

# 3. Removing elements from a list. 
# removing an item from a list using del statement
print("Before Deletion:",programming_languages)
del programming_languages[0] # delete the item at index [0]
print("After Deletion:", programming_languages)
print(programming_languages) #once remove an item using del, you cannot access the value again
print("===============================")

# removing an item using the pop() method
# pop() removes the last item in the list but you can also use it to delete any item from the list using its index
print("Before Pop:",programming_languages)
popped_language = programming_languages.pop() # assign the popped value to the variable popped_language
print("The popped language is:", popped_language)
print("After Popping:", programming_languages)
print("===============================")

# Removing an item by value using the remove() method
fruits = ["Banana","Watermelon","Orange","Mango"]
print("Before removing:",fruits)
fruits.remove("Orange") # removes the value "Orange" from the list
print("After removing:",fruits)
print("===============================")

# 4. Organizing a list 
# a). Sorting a list permanently with the sort() method
students = ["Zakir","Bonnie","David","Xavier","Carol","Alice"]
print("Before Sorting:", students)
students.sort()
print("After Sorting",students)

# sorting in reverse-alphabetic order
students.sort(reverse = True)
print("Reverse Order:", students)
print("===============================")

# b). Sorting Temporarily with the sorted() Function
print("Original list:", students) # descending alphabetical order
print(students)
print("\nSorted list:") # sorting in alphabetical order ascending
print(sorted(students))
print("\nOriginal list again:")
print(students) # output the list in original order; descending alphabetical order
print("===============================")

# c). Printing a List in Reverse Order using reverse()
# reverse() method cahnges the order of the list permanetly
cities = ["Tokyo","London","New York","Paris","Dublin"]
print("Before Reversing:",cities)
cities.reverse()
print("After Reversing:",cities)
print("===============================")

# d). Finding the Lenth of a List using len()
cities_in_africa = ["Cairo","Nairobi","Johannesburg","Accra"]
print("Number of items in the list:",len(cities_in_africa))