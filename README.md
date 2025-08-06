Python List Operations Demonstration - README
Overview
This Python script demonstrates fundamental list operations including creation, modification, sorting, and element retrieval. It serves as an educational resource for understanding basic list manipulations in Python.

Operations Demonstrated
List Initialization

python
my_list = []  # Creates empty list
Appending Elements

python
my_list.append(10)  # Adds elements individually
my_list.append(20)
my_list.append(30)
my_list.append(40)
# Result: [10, 20, 30, 40]
Inserting Elements

python
my_list.insert(1, 15)  # Inserts 15 at index position 1
# Result: [10, 15, 20, 30, 40]
Extending Lists

python
my_list.extend([50, 60, 70])  # Adds multiple elements
# Result: [10, 15, 20, 30, 40, 50, 60, 70]
Removing Elements

python
my_list.pop()  # Removes last element (70)
# Result: [10, 15, 20, 30, 40, 50, 60]
Sorting Lists

python
my_list = [40, 10, 30, 15, 50, 20, 60]
my_list.sort()  # Sorts in ascending order
# Result: [10, 15, 20, 30, 40, 50, 60]
Finding Element Index

python
my_list.index(30)  # Returns index of first occurrence
# Result: 3 (for sorted list)
Usage
Save the code as list_operations.py

Run the script:

bash
python list_operations.py
Observe the step-by-step output in terminal:

text
[10, 20, 30, 40]
[10, 15, 20, 30, 40]
[10, 15, 20, 30, 40, 50, 60, 70]
[10, 15, 20, 30, 40, 50, 60]
[10, 15, 20, 30, 40, 50, 60]
The index of 30 is: 3
Key Concepts
Mutable Operations: Lists can be modified after creation

Method Chaining: Operations build sequentially on previous results

Zero-Based Indexing: First element is at position 0

In-Place Sorting: sort() modifies the original list

Note: The final index operation assumes the list remains sorted from previous operations. Actual index values depend on current list state.
