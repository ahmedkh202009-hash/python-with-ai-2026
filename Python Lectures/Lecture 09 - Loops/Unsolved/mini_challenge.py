password = "python123"
for i in range(3):
    user_input = str(input("Enter the password: "))
    if user_input != password:
        # if i == 2:
            print(" Access denied you are blocked")
    if user_input == password:
        print("password accepted")
        break
    else:
        print("Incorrect password try again ")
