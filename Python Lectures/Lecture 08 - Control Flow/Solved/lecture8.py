#age = int(input("Enter your age: ")) 
#if age < 13: 
#print("You are a child.") 
#elif age < 20: 
#print("You are a teenager.") 
#elif age < 60: 
#print("You are an adult.") 
#else: 
#print("You are a senior citizen.") 
#print("Category check complete.") 

#example 1 
#Ask the user for their exam score and tell them if they passed (60 or above) or failed. 

score = int(input("please enter your score "))
if score > 60 :
    print("you have passed")
    print("congrats!!!!!")
elif score < 60 :
    print ("sorry you have failed")
    print ("better luck next time")

#example 2 
#Ask the user for their score and print their letter grade using multiple ranges. 

marks = int(input("please enter your marks"))
if marks >=90:
    print (" you got an A")
elif marks >=80:
    print (" you got a B")
elif marks >=70:
    print (" you got a C")
elif marks >=60:
    print (" you got a D")
else:
 print (" you got an F")

# Example 3 : 
# Recreate the "Movie Night Eligibility" idea from Lecture 6 — but now using proper if/elif/else logic with nesting, instead of pure operators. 
movie_rating = int(input ("enter minimum age for the movie "))
if movie_rating >= 18 :
    print (you are not eligile