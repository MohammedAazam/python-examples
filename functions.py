# Functions - a named block of code designed to do one specific job.

# def - defination
# def name(parameter/not necessary)

# def say_hello():
#     print("Hello!!")
# say_hello()

# parameter - variable inside a function
# def get_name(name):
#     print(f"{name}, Welcome to python class.")
# get_name("aazam") #arguments - data passing to the functions
# get_name("abc")
# get_name() - TypeError

# def sum(num1 , num2): #(10,20)
#     result=num1 + num2
#     print(f"{num1} + {num2} = {result}")
    
# sum(10,20)


# return print 

# def add(a,b):
#     return a + b

# result = add(10,50)
# print(result)

# default parameter
# def get_name(name="abc"):
#     print(f"hi, {name}")

# get_name("aazam")

# Scope of a variable 
# local variable 
# def loc_var():
#     code = 1234
#     print("the code is ", code)

# loc_var()


# global variable
# code = 1234 
# def loc_var():
#     print("the code is(inside)", code)

# loc_var()
# print("the code is", code)


# local to global

# def loc_var():
#     global code #declaring that it is a global variable
#     code = 1234
#     print("the code is ", code)

# loc_var()
# print("the code is ", code)

# Args - multiple arguments -> tuple ()

# def add(*args): 
#     # print(args)

#     total = 0 
#     for i in args:
#         total = total + i

#     return total

# print(add(1,2,3,4))


# add(name="aazam",loc="blr")
# **kwargs -> dict()
# def student_details(**kwargs):
#     print(type(kwargs))

# student_details(name="aazam",loc="blr")

# lambda functions - Anonymous functions
# lambda arguments:expression 

# def square(x):
#     return x * x
# square = lambda x: x * x
# print(square(2))
# add = lambda a,b: a + b
# print(add(10,20))


# Modules - pre-defined functions 
# import random

# colors = ["red",'green','blue']
# print(random.shuffle(colors))

# import math

# print(math.sqrt(25))

# modules - daily life excel charts math search

