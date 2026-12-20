# 9. Compare a lambda-based approach
# and a def-based approach (Lecture 16) for the same "sort by age" task on a list of tuples —
# write both, run both, and confirm identical results. 
people = [("Alice", 30), ("Bob", 25), ("Charlie", 35)]

sorted_by_age_lambda = sorted(people, key=lambda x: x[1])


def get_age(person):
    return person[1]

sorted_by_age_def = sorted(people, key=get_age)

print("Sorted by age (lambda):", sorted_by_age_lambda)
print("Sorted by age (def):", sorted_by_age_def)