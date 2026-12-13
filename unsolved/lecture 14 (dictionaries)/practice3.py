# Safe access with .get(): Using the same book dictionary, try to access a key called
# "publisher" that does NOT exist, first using book["publisher"] (observe the
# KeyError crash), and then using book.get("publisher", "Publisher
# unknown") (observe that it doesn't crash). Write one sentence explaining, in your own
# words, why .get() is safer.

book = {"title": "Harry Potter ", "author": "jk rowling", "year": 2002, "genre": "Novel"}
#book["publisher"] #"c:\Users\user\OneDrive - Creative Education Trust\Desktop\python with AI 2026\unsolved\lecture 14 (dictionary)\practice3.py", line 8, in <module>book["publisher"]    ~~~~^^^^^^^^^^^^^KeyError: 'publisher'
book.get("publisher", "Publisher unknown") 

#because get allows u to give back a message saying it is not found without 
# giving an eror which makes the system look more presentable.
