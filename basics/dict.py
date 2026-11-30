# Data type also know as Key-value pairs
# mutable - change
# know - means 
# list - index value 
# dict - keys(words)

# # keys - name,age,address - immuable & unique - Str,num
# # value - Aazam,10,BLR - str,float,int,list,dic
# student = {"name": "Aazam", "age": 10, "address":"BLR"}
# print(student["marks"]) #finding/accessing values
# print(student.get("marks")) #Best Way


# add or update dict
# student = {"name": "Aazam", "age": 10, "address":"BLR"}
# print(student)
# student["marks"] = 10
# print(student)
# student["age"] = 15
# print(student)

# .pop(key)
# student = {"name": "Aazam", "age": 10, "address":"BLR"}
# print(student)
# student.pop("age")
# print(student)

# Looping on the dict

# Method 1 - default method (keys are printed)
# for i in student:
#     print(i)

# Method 2 - values are printed
# for i in student.values():
#     print(i)

# Method 3 - Key and values both are printed 
# student = {"name": "Aazam", "age": 10, "address":"BLR"}
# for key, value in student.items():
#     print(f"{key} : {value}")