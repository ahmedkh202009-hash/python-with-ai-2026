# Given the path "folder/subfolder/report.pdf", use os.path.basename(), os.path.dirname(), and os.path.splitext() to print the filename, the folder path, and the extension separately. 
import os 
make_path = "folder/subfolder/report.pdf"
filename = os.path.basename(make_path)
folder_path = os.path.dirname(make_path)
name, extension = os.path.splitext(filename)
print("Filename:", filename)
print("Folder path:", folder_path)
print("Extension:", extension)