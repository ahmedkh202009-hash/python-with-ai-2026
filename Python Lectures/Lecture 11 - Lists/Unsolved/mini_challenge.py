cart = []
while True:
    item = input("Enter an item to add to the cart (or type done to finish): ")
    if item.lower() != 'done':
        print(f"Added {item} to the cart.")
        cart.append(item)
    elif item.lower() == 'done':
        print(f"total items in cart: {len(cart)}")
        placement = 1
        for i in cart:
                print(f"{placement}. {i}")
                placement = placement + 1
        break
    
        
    
    
    