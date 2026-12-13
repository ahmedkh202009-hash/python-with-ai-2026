# Using your Laptop class, override ram_gb on ONE specific laptop object to 16, then print both laptops' ram_gb to confirm only one changed. Also print both objects' __dict__ to see the difference.
class Laptop:
    brand = "Generic"
    ram_gb = 8


laptop1 = Laptop()
laptop2 = Laptop()
laptop1.ram_gb = 16

print(laptop1.ram_gb)
print(laptop2.ram_gb)
print(laptop1.__dict__)
print(laptop2.__dict__)
