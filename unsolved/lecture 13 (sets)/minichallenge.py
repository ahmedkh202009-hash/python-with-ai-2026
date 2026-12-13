# "Attendance Overlap Checker" Challenge: Write a program with two sets representing students who attended Monday's class and students who attended Tuesday's class. 
# Print: students who attended both days (.intersection()), 
# students who attended at least one of the two days (.union()),
#  and students who attended Monday but missed Tuesday (.difference()). 
# Format your output clearly using f-strings so it reads like a proper attendance report. 

monday = {"ahmed", "ali", "hassan", "jared"}
tuesday = {"ahmed", "ali", "hassan", "cj","zeeshan"}
print(f"attended both days: {monday.intersection(tuesday)}")
print(f"attended one of the days: {monday.union(tuesday)}")
print(f"attended only monday: {monday.difference(tuesday)}")
print(f"attended only tuesday: {tuesday.difference(monday)}")