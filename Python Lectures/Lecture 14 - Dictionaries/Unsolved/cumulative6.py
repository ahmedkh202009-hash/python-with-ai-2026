# (Combines: Lecture 7 input(), Lecture 9 for loop) — Write a program that asks the
# user, three separate times, to enter a product name 
# and its price (so 3 total input()
# calls for names, and 3 for prices 
# — or combine cleverly using a loop that runs 3 times).
# Store each product as a key-value pair in a single dictionary called inventory,
#  where the product name is the key and the price is the value. 
# After collecting all 3, print the full inventory dictionary.
inventory = {}
for i in range(3):
    product_name = input("Enter product name: ")
    product_price = int(input("Enter product price: "))
    inventory[product_name] = product_price

    print(inventory)