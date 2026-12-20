# Given two sets of numbers, use .difference() in both directions (a.difference(b) and b.difference(a)) 
# and explain in your own words why the two results are different.
nums1 = {1, 2, 3,4,5 }   #{1,2,3}          set() set()
nums2 = {4, 5, 6, 7, 8}  #{1,2,3}
print(nums1.difference(nums2))
print(nums2.difference(nums1))

# they are different because the function shows the different numbers present in the first set compared to the second set. 
# The first print statement shows the numbers that are in nums1 but not in nums2, while the second print statement shows the numbers that are in nums2 
# but not in nums1.