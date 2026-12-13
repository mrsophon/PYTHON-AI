"""name = input("Enter your name: ")
print("Hello", name)
age = float(input("Enter your age: "))

print("Next year you will be", age + 1)
"""
price = float(input("Enter price : "))

quantity = int(input("Enter quantity : "))
total = price * quantity

print("Total Price: ", total, "THB")

#:.3f ใช้กำหนดจุดทศนิยม

print(f"Total price : {total:.3f} THB")