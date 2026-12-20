# "Bank Account Simulator" Challenge: Write a program simulating a simple bank account using the return-based approach (not global). Create functions deposit(balance, amount) and withdraw(balance, amount), each returning the updated balance (make withdraw check if there are sufficient funds first, printing an error message and returning the unchanged balance if not). Start with a balance of your choice, and call these functions multiple times in a row, always updating your balance variable with the returned value, printing the balance after every transaction. 

def deposit(balance, amount):
    return balance + amount

def withdraw(balance, amount):
    if amount > balance:
        print("Insufficient funds")
        return balance
    else:
        return balance - amount


balance = 1000


balance = deposit(balance, 500)
print(f"Balance after deposit: {balance}")

balance = withdraw(balance, 200)
print(f"Balance after withdrawal: {balance}")

balance = withdraw(balance, 1500)  # This will trigger the insufficient funds message
print(f"Balance after attempted withdrawal: {balance}")
