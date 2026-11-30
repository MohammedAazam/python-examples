# 04 Entry Permission — and Goal: Both conditions must be true. Your steps 
# 1. Ask for the person's age. 
# 2. Ask whether they have an ID; accept yes or no. 
# 3. Allow entry only if age is at least 18 and ID answer is yes. 
# 4. Otherwise, print Entry denied. 
# Check your result: Age 25, ID yes → Entry allowed

age = int(input("Enter Your age: "))
id_available = str(input("Do you have an ID? YES or NO: "))

if age>=18 and id_available == "yes":
    print("Entry Allowed")
else:
    print("Entry denied")