# Looping with .items(): Create a dictionary of 4 countries and their capitals (e.g.,
# {"Pakistan": "Islamabad", "France": "Paris", ...}). Use a for loop with
# .items() to print each pair in the exact format: "The capital of Pakistan is


capitals = {"Pakistan": "Islamabad", "France": "Paris", "USA": "Washington D.C."}
for countries, cities in capitals.items():
    print(f"the capital of {countries} is {}")