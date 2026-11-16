# Set - python data type 
# 3 important rules:
# * unordered
# * unindexed 
# * No duplicates 

# fruits = {"apple", "mango", "banana"} 
# print(fruits)

# for-empty set
# fruits = set() 
# print(type(fruits))

# accessing the individual element
# fruits = {"apple", "mango", "banana"}
# for i in fruits:
#     print(i)

# numbers = {10,20,30}
# numbers.add(40) #function used to add 
# print(numbers)
# numbers.remove(20) #function used to remove
# print(numbers)

# numbers = {10,20,30}
# numbers.discard(40)
# print(numbers)

# fruits_1 = {"apple", "mango", "banana"}
# fruits_2 = {"banana", "orange", "apple"}

# all_fruits = fruits_1.union(fruits_2)
# print(all_fruits)

# common_fruits = fruits_1.intersection(fruits_2)
# # common_fruits = fruits_1 & fruits_2
# print(common_fruits)

# fruits_1 = {"apple", "mango", "banana"}
# fruits_2 = {"banana", "orange", "apple"}
# print(len(fruits_2))
# fruits.update(["orange","grapes"])
# fruits.pop()
# fruits.clear()
# print(fruits_2.difference(fruits_1))

# new_list = [1,2,1,23,4,1,2,3,4,5,1,5]
# clean_set = set(new_list)
# print(clean_set)
# final_list = list(clean_set)
# print(final_list)