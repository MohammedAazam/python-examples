# even number - 02468,10
# odd numbers - 13579

# divisiblity rule - even/2 -> 0 , 1

# operators of division -> 
# /(slash) -> decimal point
# //(double slash) -> integer as output
# %(modules) -> remainder 

number = int(input("Enter the number: "))
if number%2 == 0:
    print("Number is Even")
else:
    print("Number is Odd")
