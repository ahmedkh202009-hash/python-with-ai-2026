# (Combines: Lecture 14 dictionaries) — Given this dictionary of product prices:
# prices = {"pen": 20, "notebook": 150, "laptop": 85000}, use a
# DICTIONARY comprehension to build a new dictionary called discounted_prices,
# where every price has a 10% discount applied (multiply each price by 0.9). Print the
# result, and make sure all 3 original keys are still present with their new, discounted
# values.
prices = {"pen": 20, "notebook": 150, "laptop": 85000}
discounted_prices = {product: price * 0.9 for product, price in prices.items()}
print(discounted_prices)