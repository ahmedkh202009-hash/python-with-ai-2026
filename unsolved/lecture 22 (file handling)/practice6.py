# (Combines: Lecture 11 lists, Lecture 16 functions) — Write a function called save_notes(filename, notes_list) that takes a list of strings and writes each one to a file on its own line, using .writelines() with a list comprehension (Lecture 15) to add \n to each note automatically. Test it with a list of 4 notes.
def save_notes(filename, notes_list):
    with open(filename, 'w') as file:
        file.writelines([note + '\n' for note in notes_list])

# Test the function with a list of 4 notes
notes = ["Note 1: Buy groceries", "Note 2: Call Alice", "Note 3: Finish homework", "Note 4: Read a book"]
save_notes('notes.txt', notes)
