# Python Examples

This repository contains beginner Python examples covering input and output, operators, conditions, loops, functions, and built-in data structures.

## Run a Program

Make sure Python 3 is installed, open a terminal in this repository folder, and run:

```powershell
python <filename>.py
```

For example:

```powershell
python and.py
```

Programs marked “executed lines” run interactively and require input. Files containing mostly commented examples are reference examples: remove the `#` comments from a section to run that section.

## Table of Contents

- [and.py](#andpy)
- [dict.py](#dictpy)
- [firstprogram.py](#firstprogrampy)
- [for.py](#forpy)
- [functions.py](#functionspy)
- [if_else.py](#if_elsepy)
- [inputEx.py](#inputexpy)
- [list.py](#listpy)
- [operators.py](#operatorspy)
- [patternPrinting.py](#patternprintingpy)
- [set.py](#setpy)
- [shoppingcart.py](#shoppingcartpy)
- [string.py](#stringpy)
- [try_except.py](#try_exceptpy)
- [tuple.py](#tuplepy)
- [variables.py](#variablespy)
- [while.py](#whilepy)

---

## and.py

Demonstrates logical `and`: entry is allowed only when both the age and ID conditions are true.

| Line | Code | What it does |
|---|---|---|
| Comment lines | `# 04 Entry Permission...` and the numbered comments | Describe the exercise and do not execute. |
| `age = int(input("Enter Your age: "))` | Calls `input()` to ask for text, converts it to an integer, and stores it in `age`. |
| `id_available = str(input("Do you have an ID? YES or NO: "))` | Reads the ID answer as text and stores it in `id_available`. `str()` explicitly ensures text type. |
| `if age>=18 and id_available == "yes":` | The condition is true only if `age` is at least 18 **and** the answer is exactly `"yes"`. |
| `print("Entry Allowed")` | Executes when both conditions are true. |
| `else:` | Runs when the combined `and` condition is false. |
| `print("Entry denied")` | Displays denial for an underage person or an answer other than lowercase `yes`. |

## dict.py

Demonstrates dictionaries, a mutable key-value data type. All current code is commented, so the file does not produce output until an example is uncommented.

| Code | What it does |
|---|---|
| `# Data type also know as Key-value pairs` | Explains that dictionaries use keys and values. |
| `# mutable - change` | Notes that dictionary contents can be changed after creation. |
| `# keys - name,age,address - immuable & unique - Str,num` | Key examples and the general rule that keys should be unique and immutable. |
| `# value - Aazam,10,BLR - str,float,int,list,dic` | Value examples; dictionary values may have different types. |
| `student = {"name": "Aazam", "age": 10, "address":"BLR"}` | Example dictionary mapping names to values. |
| `print(student["marks"])` | Tries direct key access; raises `KeyError` if `"marks"` does not exist. |
| `print(student.get("marks"))` | Safely gets `"marks"` and returns `None` if it is missing. |
| `student["marks"] = 10` | Adds a new `"marks"` key or updates it if it exists. |
| `student["age"] = 15` | Updates the existing `"age"` value. |
| `student.pop("age")` | Removes `"age"` and its value from the dictionary. |
| `for i in student:` | Iterates through dictionary keys. |
| `print(i)` | Prints each key. |
| `for i in student.values():` | Iterates through dictionary values instead of keys. |
| `for key, value in student.items():` | Iterates through key-value pairs. |
| `print(f"{key} : {value}")` | Formats and prints one key and one value. |

## firstprogram.py

Demonstrates string repetition.

| Line | Code | What it does |
|---|---|---|
| `name = "makjfsk\n"` | Creates a string containing letters followed by a newline character. |
| `print(name * 10)` | Prints the string ten times. The `\n` inside the string starts a new line after each repetition. |

## for.py

Demonstrates `for` loops, `range()`, `continue`, and nested loops.

| Code | What it does |
|---|---|
| `for i in range(1,11):` | Creates a loop with `i` values from 1 through 10. |
| `if i == 5:` | Checks whether the current value is 5. |
| `continue` | Skips the rest of this iteration and moves directly to the next value. |
| `print(i)` | Prints values 1–4 and 6–10; 5 is skipped. |
| `for day in range(1,8):` | Commented example that loops for seven day numbers. |
| `savings = savings + 100` | Commented example that adds 100 to savings in every iteration. |

The commented nested-loop examples show patterns: the outer loop controls rows or outer values, the inner loop controls columns or inner values, and `print()` ends a row or outer iteration.

## functions.py

This file is primarily a reference guide and contains almost entirely commented examples.

| Code | What it does |
|---|---|
| `def say_hello():` | Defines a function with no parameters. |
| `print("Hello!!")` | Executes when `say_hello()` is called. |
| `def get_name(name):` | Defines a function that requires one `name` parameter. |
| `print(f"{name}, Welcome to python class.")` | Uses an f-string to insert the parameter value. |
| `get_name("aazam")` | Passes `"aazam"` as the argument. |
| `def sum(num1, num2):` | Defines a function receiving two parameters. |
| `result = num1 + num2` | Calculates the sum inside the function. |
| `print(f"{num1} + {num2} = {result}")` | Prints both operands and the result. |
| `def add(a,b):` / `return a + b` | Defines a function that sends a calculated value back with `return`. |
| `result = add(10,50)` | Stores the returned sum in `result`. |
| `def get_name(name="abc"):` | Gives `name` a default value used when no argument is supplied. |
| `code = 1234` inside `loc_var()` | Creates a local variable in the function. |
| `global code` | Allows assignment to affect the module-level `code` variable. |
| `def add(*args):` | Defines a function that accepts multiple positional arguments as a tuple. |
| `for i in args:` | Iterates through every positional argument. |
| `total = total + i` | Accumulates the argument values. |
| `def student_details(**kwargs):` | Defines a function accepting multiple named arguments as a dictionary. |
| `lambda x: x * x` | Creates an anonymous function that accepts `x` and returns `x * x`. |
| `square = lambda x: x * x` | Assigns a lambda function to `square`. |
| `add = lambda a,b: a + b` | Creates a lambda function that adds two arguments. |
| `import random` | Imports Python’s random-number module. |
| `random.shuffle(colors)` | Randomly rearranges the `colors` list. |
| `import math` | Imports Python’s mathematics module. |
| `math.sqrt(25)` | Calculates the square root of 25. |

## if_else.py

Checks a password and branches based on whether it matches.

| Line | Code | What it does |
|---|---|---|
| `userInput = str(input("Enter the Password: "))` | Reads text entered by the user and stores it in `userInput`. |
| `if userInput == "hello123":` | Compares the input with the exact password string. |
| `print("Welcome")` | Runs when the password matches. |
| `else:` | Runs when the password does not match. |
| `print("Please enter valid password.")` | Displays an error message for invalid input. |

## inputEx.py

Reads a product, price, and quantity, then prints shopping details and the calculated total.

| Line | Code | What it does |
|---|---|---|
| `product = input("Enter product name: ")` | Reads the product name as text. |
| `price = int(input("Enter price: "))` | Reads the price and converts it to an integer. |
| `quantity = int(input("Enter quantity: "))` | Reads the quantity and converts it to an integer. |
| `total = price * quantity` | Multiplies price by quantity. |
| `print()` | Prints a blank line. |
| `print("--- Shopping Details ---")` | Prints the report heading. |
| `print("Product:", product)` | Prints the product label and value. |
| `print("Price:", price)` | Prints the price. |
| `print("Quantity:", quantity)` | Prints the quantity. |
| `print("Total:", total)` | Prints the calculated total. |

## list.py

Demonstrates list creation and operations. Most examples are commented to allow them to be studied individually.

| Code | What it does |
|---|---|
| `student = ['Mohammed Aazam',20,True,85.5]` | Creates a list containing different data types. |
| `print(student)` | Prints the entire list. |
| `student_details = []` | Creates an empty list. |
| `fruits = ['apple','mango','banana','orange','grapes']` | Creates a list of fruit strings. |
| `fruits[0]` | Positive-index access: returns the first item. |
| `fruits[-1]` | Negative-index access: returns the last item. |
| `fruits[position] = new_item` | Changes the item at an entered position. |
| `student_details.append('BLR')` | Adds `BLR` at the end of a list. |
| `student_details.insert(2,'BLR')` | Inserts `BLR` at index 2. |
| `student_details.extend(new_list)` | Appends every item from `new_list`. |
| `fruits.remove('mango')` | Removes the first matching value. |
| `fruits.pop(-1)` | Removes the item at the entered index; `-1` is the last item. |
| `fruits.clear()` | Removes every item from the list. |
| `len(fruits)` | Returns the number of items. |
| `'mango' in fruits` | Returns `True` if mango is present and `False` otherwise. |
| `name not in student_list` | Returns `True` if name is absent from the list. |
| `list1 + list2` | Concatenates two lists into a new list. |
| `numbers * 4` | Repeats the list elements four times. |
| `numbers[1:5]` | Slices from index 1 up to, but not including, index 5. |
| `numbers[:5]` | Slices from the beginning through index 4. |
| `numbers[2:]` | Slices from index 2 to the end. |
| `numbers[-3:-1]` | Slices using negative indexes. |
| `numbers[::2]` | Slices every second item. |
| `for i in fruits:` | Iterates by value. |
| `for i in range(len(numbers)):` | Iterates by numeric index. |
| `total = total+i` | Adds a list value to the running total. |
| `if i > 50:` | Included in a sample filter for values greater than 50. |
| `if i % 2 != 0:` | Tests whether a value has a remainder when divided by 2; therefore it is odd. |
| `count = count + 1` | Adds one to the odd-number count. |

## operators.py

Demonstrates arithmetic and comparison operators using `a = 10` and `b = 10`.

| Line | Code | What it does |
|---|---|---|
| `a = 10` | Stores 10 in `a`. |
| `b = 10` | Stores 10 in `b`. |
| `a + b` | Addition; result is 20. |
| `a - b` | Subtraction; result is 0. |
| `a * b` | Multiplication; result is 100. |
| `a / b` | True division; returns a float, 1.0. |
| `a // b` | Floor division; ignores the remainder and returns 1. |
| `a % b` | Modulus; returns the remainder, 0. |
| `a ** b` | Exponentiation; calculates 10 to the power of 10. |
| `a>b` | Tests whether `a` is greater than `b`; false here. |
| `a<b` | Tests whether `a` is less than `b`; false here. |
| `a>=b` | Tests greater-than-or-equal; true here. |
| `a<=b` | Tests less-than-or-equal; true here. |
| `a==50` | Tests equality with 50; false here. |
| `a!=50` | Tests inequality with 50; true here. |

## patternPrinting.py

Uses nested loops to generate patterns. The nested loop examples are commented.

| Code | What it does |
|---|---|
| `for i in range(3):` | Executes the outer loop three times. |
| `for j in range(3):` | Executes the inner loop three times for each outer iteration. |
| `print("*", end=" ")` | Prints one asterisk without moving to the next line, adding a space afterward. |
| `print()` | Moves to the next line after an inner row finishes. |
| `for i in range(1,5):` | Uses row numbers from 1 through 4. |
| `for j in range(i):` | Controls how many inner-loop iterations occur for each row. |
| `for k in range(j):` | Provides another nested level for the nested-pattern example. |

## set.py

Demonstrates set rules and operations.

| Code | What it does |
|---|---|
| `fruits = {"apple", "mango", "banana"}` | Creates an unordered set with no duplicate values. |
| `for i in fruits:` | Iterates over set elements. Set element order is not guaranteed. |
| `fruits = set()` | Creates an empty set; `{}` would create a dictionary instead. |
| `numbers.add(40)` | Adds 40 if it is not already present. |
| `numbers.remove(20)` | Removes 20; raises `KeyError` if 20 is absent. |
| `numbers.discard(40)` | Removes 40 if present and does nothing if absent. |
| `fruits_1.union(fruits_2)` | Returns all elements appearing in either set. |
| `fruits_1.intersection(fruits_2)` | Returns elements shared by both sets. |
| `fruits_1 & fruits_2` | Alternative operator form for intersection. |
| `numbers.update(["orange","grapes"])` | Adds every item in the provided iterable to a set. |
| `fruits.pop()` | Removes and returns an arbitrary set element. |
| `fruits.clear()` | Removes all elements. |
| `fruits_2.difference(fruits_1)` | Returns elements present in `fruits_2` but not `fruits_1`. |
| `clean_set = set(new_list)` | Removes duplicate list values by converting to a set. |
| `final_list = list(clean_set)` | Converts the set back to a list. |

## shoppingcart.py

Calculates a three-product subtotal, 50% discount, and final bill.

| Line | Code | What it does |
|---|---|---|
| `product_name1 = str(input("Product 1: "))` | Reads and stores the first product name. |
| `price_1 = float(input("Price: "))` | Reads the first price as a decimal number. |
| `quantity_1 = int(input("Quantity: "))` | Reads the first quantity as an integer. |
| `total_1 = price_1 * quantity_1` | Calculates the first product total. |
| `product_name2 = str(input("Product 2: "))` | Reads and stores the second product name. |
| `price_2 = float(input("Price: "))` | Reads the second price as a decimal number. |
| `quantity_2 = int(input("Quantity: "))` | Reads the second quantity as an integer. |
| `total_2 = price_2 * quantity_2` | Calculates the second product total. |
| `product_name3 = str(input("Product 3: "))` | Reads and stores the third product name. |
| `price_3 = float(input("Price: "))` | Reads the third price as a decimal number. |
| `quantity_3 = int(input("Quantity: "))` | Reads the third quantity as an integer. |
| `total_3 = price_3 * quantity_3` | Calculates the third product total. |
| `subtotal = total_1 + total_2 + total_3` | Adds all product totals. |
| `print("Subtotal: ", subtotal)` | Prints the subtotal. |
| `discount = subtotal * 50 / 100` | Calculates a 50% discount. |
| `print("Discount: ", discount)` | Prints the discount amount. |
| `final = subtotal - discount` | Subtracts the discount from the subtotal. |
| `print("Final Bill: ", final)` | Prints the amount due. |

## string.py

Demonstrates string indexing and common string methods. Only `name = "cat"` and the `len(name.strip())`/`name.strip()` examples are active in the current file.

| Code | What it does |
|---|---|
| `name = "cat"` | Creates a string containing three characters. |
| `name.upper()` | Commented example that returns `CAT`. |
| `name.lower()` | Commented example that returns `cat`. |
| `len(name)` | Commented example that returns the number of characters. |
| `name.capitalize()` | Commented example that uppercases the first letter and lowercases the rest. |
| `name.replace("good","bad")` | Commented example that replaces matching text. |
| `name.replace("c","b")` | Commented example that replaces `c` with `b`. |
| `name.strip()` | Returns a copy with starting and ending whitespace removed. |
| `len(name.strip())` | Counts characters after outer whitespace is removed. |
| `name[1]` | Returns the character at positive index 1. |
| `name[3:8]` | Returns characters from index 3 up to index 8. |
| `name[-1]` | Returns the last character. |
| `name[-1:-5:-1]` | Returns a reverse slice. |
| `name[-4:]` | Returns the substring beginning four positions from the end. |

## try_except.py

Demonstrates input conversion and division with handled exceptions.

| Line | Code | What it does |
|---|---|---|
| `num = int(input("Enter the number: "))` | Reads a value and attempts conversion to an integer. |
| `print(100 / num)` | Divides 100 by the entered number. |
| `except ValueError:` | Handles failure to convert entered text into an integer. |
| `print("Invalid Input")` | Reports a non-integer input. |
| `except ZeroDivisionError:` | Handles division by zero. |
| `print("You can't divide by 0")` | Reports that zero cannot be used as the divisor. |
| `finally:` | Introduces code that always runs after the `try` and `except` blocks. |
| `print("Stopped")` | Confirms that exception handling and program cleanup reached this point. |

## tuple.py

Introduces immutable tuples and tuple methods. Almost every example is commented.

| Code | What it does |
|---|---|
| `colors = ("red","green","blue")` | Creates a tuple of strings. |
| `num = ("a")` | Does **not** create a tuple; it creates a string because there is no trailing comma. |
| `student_details = "aazam" , "blr" , "CS" ,200` | Python automatically creates a tuple due to comma-separated values. |
| `fruit1 = fruits[0]` | Gets the first tuple item. |
| `fruit2 = fruits[1]` | Gets the second tuple item. |
| `fruit3 = fruits[-1]` | Gets the final tuple item. |
| `fruits[2] = "Chiku"` | Commented mutation attempt; tuples do not support item assignment and raise `TypeError`. |
| `marks.index(75)` | Returns the index of the first 75 in the tuple. |
| `marks.count(75)` | Counts how many 75 values exist. |
| `name, age, city = user_info` | Unpacks tuple values into separate variables. |
| `temp_list = list(fruits)` | Converts the tuple to a mutable list. |
| `temp_list.append("chiku")` | Adds a value to the temporary list. |
| `fruits = tuple(temp_list)` | Converts the modified list back to a tuple. |

## variables.py

Collects a name, age, and hobby, then prints a formatted introduction.

| Line | Code | What it does |
|---|---|---|
| `name = input("Enter you name: ")` | Reads the user's name and stores it in `name`. |
| `age = input("Enter you age: ")` | Reads the user's age as text, not an integer. |
| `hobby = input("Enter you Favorite Hobby: ")` | Reads the user's favorite hobby as text. |
| `print("--- Personal Introduction ---")` | Prints a section heading. |
| `print("Name: " + name)` | Concatenates the name label and name with `+`. |
| `print("Age: " + age)` | Concatenates the age label and age text with `+`. |
| `print("Hobby: " + hobby)` | Concatenates the hobby label and hobby text with `+`. |

## while.py

Demonstrates a `while` loop, loop counting, and `continue`.

| Line | Code | What it does |
|---|---|---|
| `count = 1` | Initializes the loop counter. |
| `while count <= 5:` | Repeats while `count` is 5 or less. |
| `count = count + 1` | Increases the counter by 1. |
| `if count == 3:` | Checks whether the current count equals 3. |
| `continue` | Skips `print(count)` for count 3. |
| `print(count)` | Prints counts 2, 4, 5, and 6 under the active example. |

The commented section also demonstrates printing 1–5 and printing a 7-times table. The table example increments `i` to avoid an infinite loop.
