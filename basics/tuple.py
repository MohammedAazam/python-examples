# Tuple - Another Data Type in Python 
# Immutable - once create, can't be changed

# colors = ("red","green","blue")
# print(colors)

# Interview Question on Checking the Tuple
# num = ("a")
# print(type(num)) 

# auto tuple
# student_details = "aazam" , "blr" , "CS" ,200
# print(type(student_details))


# fruit1 = fruits[0]
# fruit2 = fruits[1]
# fruit3 = fruits[-1]
# print(fruit1)
# print(fruit2)
# print(fruit3)

# immutable example 
# fruits = ("mango","banana","apple")
# fruits[2] = "Chiku"
# print(fruits)

# Tuple Methods
# .count(value) - returns the count of the element from tuple 
# .index(value) - returns index value of 1st occurence
# marks = (80,90,75,60,80,80,75)
# print(marks.index(75))  
# print(marks.count(75))

# Tuple Unpacking 
# user_info = ("aazam", 10, "BLR")
# name, age, city = user_info
# print(name)
# print(age)
# print(city)

# tuple -> list -> tuple
# fruits = ("mango","banana","apple")

# temp_list = list(fruits)
# temp_list.append("chiku")

# fruits = tuple(temp_list)
# print(type(fruits))