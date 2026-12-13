# (Combines: Lecture 14 dictionaries) -- Extend Exercise 9: instead of a list, build and return a DICTIONARY mapping each package name to its version number, by splitting each line on ==.
def list_installed_packages(filename):
    packages = {}
    with open(filename, "r") as file:
        for line in file:
            if "==" in line:
                name, version = line.strip().split("==")
                packages[name] = version
    return packages


print(list_installed_packages("requirements.txt"))
