
#Ask the user for a number and print whether it's positive, negative, or zero using if/elif/else. 

# number = int(input("enter a number"))
# if number > 0 :
#     print("your number is a positive integer")
# elif number < 0 :
#     print ("your number is a negative integer ")
# else:
#     print("your number is zero") 

# #Ask the user for a temperature and print "Hot" if above 35, "Warm" if between 20 and 35, and "Cold" otherwise — using elif. 

# temperature =  float(input("enter your temprature in celcius"))
# if temperature >35 :
#     print("hot")
# elif 35 > temperature  and temperature < 20 : 
#     print("warm")
# elif temperature < 20 :
#     print("cold")


#atm challenge 
balance = float(input("please enter your balance:"))
withdrawal = float(input("please enter your withdrawal amount:"))
if withdrawal > balance : 
    print ("insufficient funds")
elif balance == withdrawal :
    print("your balance is now zero")
elif balance > withdrawal :
    new_balance = balance - withdrawal
    print("your new balance is :", new_balance)
