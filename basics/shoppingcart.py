#product 1
product_name1 = str(input("Product 1: "))
price_1 = float(input("Price: "))
quantity_1 = int(input("Quantity: "))
total_1 = price_1 * quantity_1

#product 2
product_name2 = str(input("Product 2: "))
price_2 = float(input("Price: "))
quantity_2 = int(input("Quantity: "))
total_2 = price_2 * quantity_2

#product 3
product_name3 = str(input("Product 3: "))
price_3 = float(input("Price: "))
quantity_3 = int(input("Quantity: "))
total_3 = price_3 * quantity_3

subtotal = total_1 + total_2 + total_3
print("Subtotal: ",subtotal) 
discount = subtotal * 50 / 100 
print("Discount: ",discount) 

final = subtotal - discount
print("Final Bill: ",final) 