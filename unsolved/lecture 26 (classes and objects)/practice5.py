# Set an instance attribute on an object, print it, then del that instance attribute and print the attribute again -- confirm it falls back to the class attribute. Check __dict__ before and after the del.
class Phone:
    brand = "Samsung"


phone = Phone()
phone.brand = "Apple"
print(phone.brand)
print(phone.__dict__)

del phone.brand
print(phone.brand)
print(phone.__dict__)
