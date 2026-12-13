# .setdefault() in practice: Start with an empty dictionary called visit_count.
# Using .setdefault(), add three cities as keys, each starting with a value of 0. Then,
# manually increase the value for one specific city by 1 using normal key assignment, and
# print the final dictionary.

visit_count = {}
visit_count.setdefault("New York", 0)
visit_count.setdefault("London", 0)
visit_count.setdefault("Tokyo", 0)
visit_count["New York"] =1
print(visit_count)