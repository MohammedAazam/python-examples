# list - a data structure 


# student = ['Mohammed Aazam',20,True,85.5]
# print(student) # Multiple values of different dataTypes

# Empty List
# student_details = []

# Indexing
# fruits = ['apple','mango','banana','orange','grapes']
# print(fruits[0]) #postive
# print(fruits[-1]) #negative
# print(fruits[5]) #list index out of range

# Accessing using For loop 
# fruits = ['apple','mango','banana','orange','grapes']

# for fruit in fruits:
#     print(fruit)

# # accessing using indexes and range
# fruits = ['apple','mango','banana','orange','grapes']

# for i in range(3):
#     print(fruits[i])

# i = 0
# fruits[0] apple
# i = 1
# fruits[1] mango

# mutability - feature 
# fruits = ['apple','mango','banana','orange','grapes']
# print(fruits)
# fruits[3] = 'Chiku'
# print(fruits)
# fruits[3] = 'Cheeku'
# print(fruits)

# user input for mutability
# fruits = ['apple','mango','banana','orange','grapes']
# print(fruits)

# position = int(input("Enter the position to change: "))
# new_item = str(input("Enter the new value to be changed: "))

# fruits[position] = new_item
# print(fruits)


# student_details = ["Mohammed Aazam",25]
# print(student_details)
# student_details.append('BLR')
# student_details.insert(2,'BLR')
# new_list = ['blr','pin code']
# student_details.extend(new_list)
# print(student_details)


# fruits = ['apple','mango','banana','orange','grapes']
# print(fruits)
# fruits.remove('mango') #value is requied 
# fruits.pop(-1)
# fruits.clear()
# print(fruits)

# fruits = ['apple','mango','banana','orange','grapes']
# print(len(fruits))

# in - True or false 
# print('mango' in fruits)

# student_list = ['aazam', 'abc', 'python', 'rahul']

# name = input("enter your name: ")

# if name not in student_list:
#     print("Allowed")
# else:
#     print("Not Allowed")

# List concatenation (+)
# list1 = [10,20,30]
# list2 = [40,50,60]

# new_list = list1 + list2
# print(new_list)
# print(list1)
# print(list2)

# List repetition (*)

# numbers = [1,2,3]
# print(numbers * 4)

# List Slicing 

# print(numbers[1:5]) 
#ListName[start_index:ending_index]

# slicing from the beginning 
# print(numbers[:5])

# slicing to the end 
# print(numbers[2:])

# Negative Slicing
# print(numbers[-3:-1])


# Step Slicing
# print(numbers[::2])
# ListName[start_index:ending_index:Step_value]

# numbers = [10,20,30,40,50,60,70,80]

# print(numbers[0:-1:1])
# print(numbers[-1:-8:-2])

# Value-based loop
# fruits = ["apple","mango","banana","orange"]
# for i in fruits:
#     print(i)

# Find the total using the value based loop
# score = [12,34,43,21,30]
# total = 0
# for i in score:
#     total = total+i
#     print(total)

# Index-based loop
# numbers = [10,20,30,40]
# for i in range(len(numbers)):
#     if i == 1:
#         numbers[i] = 2
#     print(i , numbers[i])


# Print all numbers in data that are strictly greater than 50.
# print, data > 50
# for i in data:
#     if i > 50:
#         print(i)

# data = [15, 26, 33, 40, 55, 68, 72, 81, 90]
# count = 0
# Count how many odd numbers exist in the list.
# for i in data:
#     if i % 2 != 0: #modulus % 
#         print(i)
#         count = count + 1
# print(count)

# List - Data Type in python