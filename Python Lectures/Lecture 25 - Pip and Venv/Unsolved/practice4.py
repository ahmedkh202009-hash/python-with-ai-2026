# (Combines: Lecture 16 functions) -- Write a function called list_installed_packages(filename) that reads a requirements.txt-style file and returns a list of just the package names (without the ==version part), using .split("==") (Lecture 10).
def list_installed_packages(filename):
    names = []
    with open(filename, "r") as file:
        for line in file:
            if "==" in line:
                names.append(line.strip().split("==")[0])
    return names


print(list_installed_packages("requirements.txt"))
