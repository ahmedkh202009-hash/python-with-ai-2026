# (Combines: Lecture 14 dictionaries, Lecture 15 comprehensions) — Given a list of filenames with mixed extensions, use a list comprehension with os.path.splitext() to build a dictionary counting how many files exist per extension type. 
import os
filenames = ["file1.txt", "file2.pdf", "file3.txt", "file4.docx", "file5.pdf"]
extension_counts = [os.path.splitext(filename)[1] for filename in filenames]
extension_dict = {ext: extension_counts.count(ext) for ext in extension_counts}
print(extension_dict)
