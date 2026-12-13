# Problem: Create a Book class that requires a title and author. 
# step 1 -create a class.
# step 2 - class will have 2 attributes (title,author).
# step 3 - create constructor 
# step 4 - initialize values(self.title, self.author).intialize the values of the attributes through .self inside the constructor
# step 5 -  values will come from book(title,author)when creating an object of the class.

# class Book:
#     def __init__(self,author,title):
#         self.title = title
#         self.author = author

# book1 = Book("xyz","abc")
# print(book1)
# print(book1.title)
# print(book1.author)



# lecture 28:

# Problem: Create a Person class with a method that greets using the person's own name.

# step1 - create a class named Person
# step2 - create a contructor that initializes the NAME attribute and use .self for the attribute to be poiinted to a specific object
# step3 - create a method using an f string and self.name to greet the person by their entered name.

# class Person:
#     def __init__(self,name):
#         self.name = name
        
#     def greet(self):
#         print(f"Hello, my name is {self.name}.")

# ali1 = Person("Ali")
# ali1.greet()



# Create a Student class with a private __grade and a getter. 

# class Student:
#     def __init__(self, name, grade):
#         self.name = name
#         self.__grade = grade  # Private attribute


#     def get_grade(self):
#         return self.__grade  # Getter method for the private attribute
# student1 = Student("John", "A")
# print(student1.name) 
# print(student1.get_grade())


# A buggy program has been created on purpose. Find and fix the bugs. 

class Animal: 
    def __init__(self, name):
        self.name = name 
 
    def speak(self):
        print(f"{self.name} makes a sound.") 
 
class Dog(Animal): 
    def __init__(self, name, breed):
        super().__init__(name) 
        self.breed = breed 
 
    def speak(self): 
        super().speak() 
        print(f"{self.name} says Woof!") 
 
d = Dog("Rex", "Labrador") 
d.speak()


     

