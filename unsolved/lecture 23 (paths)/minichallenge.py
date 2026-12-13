# "Folder Organizer" Challenge: Write a program that starts with a list of filenames (make up your own, mixing extensions like .txt, .csv, .jpg). Using os.path.splitext(), organize them into a dictionary where each key is an extension and each value is a list of filenames with that extension. Then, for each extension found, create a folder named after it (e.g., a folder called "txt_files") using os.makedirs() with exist_ok=True, and print a summary of how many files would go into each folder. 
import os 

files = ["document1.txt", "image1.jpg", "data.csv", "notes.txt", "photo.png", "report.pdf", "script.py"]

file_dict = {}
for file in files:
    name, ext = os.path.splitext(file)
    if ext not in file_dict:
        file_dict[ext] = []
    file_dict[ext].append(file)

for ext, filenames in file_dict.items():
    folder_name = f"{ext[1:]}_files"
    os.makedirs(folder_name, exist_ok=True)
    print(f"{len(filenames)} files would go into the '{folder_name}' folder.")