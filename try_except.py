# # num = int(input("Enter the number: "))
# # print(num)

# # safe method 
# try:
#     num = int(input("Enter the number: "))
#     print(num)
# except:
#     print("Invalid Input")

# creating an account of youtube 
# gmail - @
# password - A@12
# Ph-number - 10 digits +91

# try - except 
try:
    num = int(input("Enter the number: "))
    print(100 / num)
except ValueError:
    print("Invalid Input")
except ZeroDivisionError:
    print("You can't divide by 0")
finally:
    print("Stopped")