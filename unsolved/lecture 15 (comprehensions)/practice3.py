# Conditional expression (relabeling, not filtering): Given temperatures = [15,
# 32, 28, 5, 40], use a list comprehension with if...else (NOT a filter) to create a
# new list called weather_labels, where each temperature becomes "hot" if it's 30 or
# above, otherwise "cold". Confirm your result list has exactly 5 items — the same count
# as the original — since nothing should be filtered out here.

temperatures = [15, 32, 28, 5, 40]
weather_labels = ["hot" if temp >= 30 else "cold" for temp in temperatures]
print(weather_labels)