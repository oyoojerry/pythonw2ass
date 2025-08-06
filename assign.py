# Create an empty list to store items later
my_list = []


# Create an empty list
my_list = []

# Append elements to the list one by one
my_list.append(10)  # Add 10 to the list
my_list.append(20)  # Add 20 to the list
my_list.append(30)  # Add 30 to the list
my_list.append(40)  # Add 40 to the list

# Print the final list to verify
print(my_list)



# Insert the value 15 at the second position (index 1)
my_list.insert(1, 15)

# Print the updated list to verify the result
print(my_list)



# Existing list
my_list = [10, 15, 20, 30, 40]

# Create another list to add to my_list
new_items = [50, 60, 70]

# Extend my_list by adding elements from new_items
my_list.extend(new_items)

# Print the updated list to verify the result
print(my_list)



# Current list with several elements
my_list = [10, 15, 20, 30, 40, 50, 60, 70]

# Remove the last element using pop()
my_list.pop()  # This removes 70

# Print the updated list to verify
print(my_list)



# Assume we have an unsorted list
my_list = [40, 10, 30, 15, 50, 20, 60]

# Sort the list in ascending order using sort()
my_list.sort()

# Print the sorted list to verify the result
print(my_list)



# Assume we have a list with some values
my_list = [10, 15, 20, 30, 40, 50, 60, 70]

# Find the index of the value 30 using the index() method
index_of_30 = my_list.index(30)

# Print the index
print("The index of 30 is: - assign.py:70", index_of_30)


