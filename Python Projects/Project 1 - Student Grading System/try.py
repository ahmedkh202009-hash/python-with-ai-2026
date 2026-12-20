from students import clean_name, find_key, find_subject

students = {"Ali": {"Math": 85, "Science": 90, "English": 78}}
print(clean_name("  Ali  "))          # Ali
print(find_key(students, " aLI "))    # Ali
print(find_subject("sCiEnCe"))        # Science
find_subject("art")                   # error: Unknown subject 'art'...