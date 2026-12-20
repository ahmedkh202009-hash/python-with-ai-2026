# Function using earlier-lecture logic: Write a function called apply_discount that takes a price and a discount_percentage, and returns the final price after the discount is subtracted (e.g., apply_discount(1000, 10) should return 900, since 10% of 1000 is 100). Test it with at least 2 different discount percentages.
def apply_discount(price, discount_percentage):
    discount_amount = price * (discount_percentage / 100)
    final_price = price - discount_amount
    return final_price

# Test 
print(apply_discount(1000, 10))  # Expected output: 900
print(apply_discount(1000, 20))  # Expected output: 800