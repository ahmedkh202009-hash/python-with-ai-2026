# "Simple Inventory System with Nested Details" Challenge: Write a program that starts with
# a nested dictionary representing a small shop's inventory, where each key is a product name,
# and each value is ANOTHER dictionary containing "quantity" and "price" (e.g., {"pen":
# {"quantity": 50, "price": 10}, "notebook": {"quantity": 20, "price":
# 150}}). Ask the user, in a loop, to type a product name; if it exists (check with in), print its
# quantity and price using an f-string; if it doesn't exist, print a friendly "not found" message using
# .get() where appropriate. Let the user type "done" to stop the loop. This challenge
# deliberately combines direct key access, .get(), in, and nested dictionary access — all in one
# small program

products = {"pen": {"quantity": 50, "price": 10}, "notebook": {"quantity": 20, "price": 150}}

while True:
    product_name = input("Enter a product name (or type done to finzish): ")
    if product_name.lower() == "done":
        break
    if product_name in products:
        quantity = products[product_name]["quantity"]
        price = products[product_name]["price"]
        print(f"The {product_name} has a quantity of {quantity} and costs {price}.")
    else:
        print(products.get(product_name, "Product not found."))