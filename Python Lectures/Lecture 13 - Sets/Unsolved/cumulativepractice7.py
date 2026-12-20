# 7. Given a list (Lecture 11) of email addresses (some duplicated), 
# convert it into a set to remove duplicates, 
# then loop through it and use .split("@") (Lecture 10) 
# to print just the username part of each unique email

emails = ["123@gmail.com","123@gmail.com", "456@yahoo.com", "789@hotmail.com"]
unique_emails = set(emails)
for i in unique_emails:
    print(i)
    print(i.split("@")[0])