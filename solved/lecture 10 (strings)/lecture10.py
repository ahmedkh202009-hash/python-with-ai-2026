# name = "Python"
# print(name[0]) # This line prints the first character of the string "Python", which is 'P'.
# print(name[3]) # This line prints the fourth character of the string "Python", which is 'h'.(indexing starts from 0, so index 3 refers to the fourth character, which is 'h', here we not specify the range, so it will print the character at index 3 if we specify the range it will print the characters from index 0 to index 3, not including index 3)
# print(name[-1]) # This line prints the last character of the string "Python", which is 'n'.(negative indexing starts from the end of the string, so -1 refers to the last character)
# print(name[0:3]) # This line prints the first three characters of the string "Python", which is 'Pyt'.(range from index 0 to index 3, not including index 3)
# print(name[2:5]) # This line prints the third to fifth characters of the string "Python", which is 'tho'.(range from index 2 to index 5, not including index 5)
# print(name[:4]) # This line prints the first four characters of the string "Python", which is 'Pyth'. (range from the start to index 4, not including index 4)

# len = total no of characters in the string
for i in range(len(name)):
    print(len(name))  # This line prints the length of the string "Python", which is 6.
    print(name[i])  # This loop iterates through each character in the string "Python" and prints them one by one.

# for i in name:
#     print(i)  # This loop iterates through each character in the string "Python" and prints them one by one.
# # ***************************************************
# message2 = '''
# kjlksjdl
#     jlksdjskl
#     lllll
# '''
